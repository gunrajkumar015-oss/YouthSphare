from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Post, Comment, PostImage, PostCodeSnippet
from hubs.models import Hub


# Create your views here.


def feed_index(request):
    """Main Smart Feed Page"""
    feed_type = request.GET.get('feed', 'trending')
    hubs = Hub.objects.all()
    
    if feed_type == 'following' and request.user.is_authenticated:
        posts = Post.objects.filter(hub__members=request.user).order_by('-created_at')
    else:
        # Trending Feed by default (ordered by score)
        posts = Post.objects.all().order_by('-created_at')

    context = {
        'posts': posts,
        'hubs': hubs,
        'current_feed': feed_type,
    }
    return render(request, 'posts/feed.html', context)

@login_required
def create_post(request):
    """HTMX Post Creation Endpoint"""
    if request.method == 'POST':
        hub_id = request.POST.get('hub_id')
        hub = get_object_or_404(Hub, id=hub_id)
        title = request.POST.get('title')
        content = request.POST.get('content')      
        is_anon = request.POST.get('is_anonymous') == 'on'

        post = Post.objects.create(
                    hub=hub,
                    author=None if is_anon else request.user,
                    is_anonymous=is_anon,
                    title=title,
                    content=content,            
                )
        
        # 2. Multiple Images Process Karo
        images = request.FILES.getlist('images')
        for img in images:
            PostImage.objects.create(post=post, image=img)

        # 3. Multiple Code Snippets Process Karo
        titles = request.POST.getlist('code_titles[]')
        languages = request.POST.getlist('code_languages[]')
        codes = request.POST.getlist('codes[]')

        for title, lang, code_content in zip(titles, languages, codes):
            if code_content.strip():  # Khali snippet ignore karein
                PostCodeSnippet.objects.create(
                    post=post,
                    title=title.strip() if title.strip() else 'code_snippet.txt',
                    language=lang.strip() if lang.strip() else 'javascript',
                    code=code_content.strip()
                )

               
        

        if request.headers.get('HX-Request'):
            return render(request, 'posts/partials/post_card.html', {'post': post})

    return HttpResponse(status=400)

@login_required
def toggle_post_like_dislike(request, pk):
    post = get_object_or_404(Post, id=pk)
    user = request.user
    action = request.POST.get('action')
    if action == 'like':
        if post.likes.filter(id=user.id).exists():
            post.likes.remove(user)
        else:
            post.dislikes.remove(user)
            post.likes.add(user)  

    elif action == 'dislike':          
        if post.dislikes.filter(id=user.id).exists():
            post.dislikes.remove(user)
        else:
            post.likes.remove(user)
            post.dislikes.add(user)   

    return render(request, 'posts/partials/like_dislike_buttons.html', {'post' : post})          

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.filter(parent=None).order_by('-created_at')
    return render(request, 'posts/post_detail.html', {'post': post, 'comments': comments})

@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        content = request.POST.get('content')
        parent_id = request.POST.get('parent_id')
        parent_comment = Comment.objects.get(id=parent_id) if parent_id else None
        
        comment = Comment.objects.create(
            post=post,
            author=request.user,
            content=content,
            parent=parent_comment
        )
        
        if request.headers.get('HX-Request'):
            return render(request, 'posts/partials/comment_item.html', {'comment': comment})
            
    return redirect('post_detail', pk=pk)
