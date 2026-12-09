
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Confession, Hub
from .forms import ConfessionForm
from django.contrib import messages
from django.contrib.auth.models import User
from posts.models import Post, PostImage, PostCodeSnippet
from django.http import HttpResponse, HttpResponseForbidden

# Create your views here.




def hub_list(request):
    """
    Displays all available hubs with search functionality
    """
    query = request.GET.get('q', '')
    hubs = Hub.objects.all()
    
    if query:
        hubs = hubs.filter(name__icontains=query) | hubs.filter(description__icontains=query)
    
    context = {
        'hubs': hubs,
        'query': query,
    }
    return render(request, 'hubs/hub_list.html', context)


@login_required
def create_hub(request):
    """
    Creates a new community hub
    """
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()
        
        if not name:
            messages.error(request, "Hub name cannot be empty.")
            return render(request, 'hubs/create_hub.html')
            
        # Check for duplicate hub name
        if Hub.objects.filter(name__iexact=name).exists():
            messages.error(request, f"A hub named '{name}' already exists.")
            return render(request, 'hubs/create_hub.html')

        # Create Hub
        hub = Hub.objects.create(
            name=name,
            description=description,
        )
        
        # Add creator to members if ManyToMany members field exists
        if hasattr(hub, 'members'):
            hub.members.add(request.user)

        messages.success(request, f"Hub '#{hub.name}' created successfully! 🎉")
        return redirect('hub_detail', slug=hub.slug)

    return render(request, 'hubs/create_hub.html')

@login_required
def hub_detail(request, slug):
    hub = get_object_or_404(Hub, slug=slug)
    posts = hub.posts.all().order_by('-created_at')
    is_member = request.user in hub.members.all()
    return render(request, 'posts/hub_detail.html', {'hub': hub, 'posts': posts, 'is_member': is_member})

@login_required
def toggle_hub_membership(request, slug):
    hub = get_object_or_404(Hub, slug=slug)
    if request.user in hub.members.all():
        hub.members.remove(request.user)
        joined = False
    else:
        hub.members.add(request.user)
        joined = True
        
    if request.headers.get('HX-Request'):
        return render(request, 'posts/partials/hub_join_btn.html', {'hub': hub, 'is_member': joined})
    return redirect('hub_detail', slug=slug)



@login_required
def delete_hub_post(request, slug, post_id):
    """
    Admin/Creator can delete any post inside their Hub.
    Author can also delete their own post.
    """
    hub = get_object_or_404(Hub, slug=slug)
    post = get_object_or_404(Post, id=post_id, hub=hub)

    # Permission Check: Sirf Hub Admin ya Post Author delete kar sakta hai
    if request.user == hub.creator or request.user == post.author or request.user.is_staff:
        if request.method == 'POST':
            post.delete()
            if request.headers.get('HX-Request'):
                return HttpResponse("")  # HTMX response to remove element from DOM
            return redirect('hub_detail', slug=slug)
            
    return HttpResponseForbidden("Aapke paas is post ko delete karne ki permission nahi hai.")

@login_required
def remove_hub_member(request, slug, member_id):
    """
    Hub Admin/Creator can remove members from the hub.
    """
    hub = get_object_or_404(Hub, slug=slug)
    
    if request.user == hub.creator or request.user.is_staff:
        member_to_remove = get_object_or_404(User, id=member_id)
        if member_to_remove != hub.creator:  # Creator khud ko remove nahi kar sakta
            hub.members.remove(member_to_remove)
            
        if request.headers.get('HX-Request'):
            return render(request, 'hubs/partials/member_count.html', {'hub': hub})
            
    return redirect('hub_detail', slug=slug)

def confession_feed(request):
    """Main Feed Page View"""
    form = ConfessionForm()
    confessions = Confession.objects.all()
    context = {
        'form': form,
        'confessions': confessions,
    }
    return render(request, 'confessions/feed.html', context)

@login_required
def create_confession(request):
    """HTMX Endpoint: Submits Form and Returns Single Card Partial"""
    if request.method == 'POST':
        form = ConfessionForm(request.POST)
        if form.is_valid():
            confession = form.save(commit=False)

            if hasattr(confession, 'author'):
                confession.author = request.user

            confession.save()    
            
            # If request is HTMX, return only the newly created card partial
            if request.headers.get('HX-Request'):
                return render(
                    request, 
                    'confessions/partials/confession_card.html', 
                    {'confession': confession}
                )

            return redirect('confession_feed')
        
        # Form error response via HTMX
        if request.headers.get('HX-Request'):
            return render(
                request, 
                'confessions/feed.html', 
                {'form': form}, 
                status=422
            )

    return HttpResponse(status=400)


@login_required
def toggle_like_dislike(request, pk):
    confession = get_object_or_404(Confession, id=pk)
    user = request.user
    action = request.POST.get('action')  # 'like' ya 'dislike'

    if action == 'like':
        if confession.likes.filter(id=user.id).exists():
            # Agar pehle se liked hai, toh remove kar do (Unlike)
            confession.likes.remove(user)
        else:
            # Agar dislike par tha, toh pehle dislike hatao
            confession.dislikes.remove(user)
            confession.likes.add(user)

    elif action == 'dislike':
        if confession.dislikes.filter(id=user.id).exists():
            # Agar pehle se disliked hai, toh remove kar do (Undislike)
            confession.dislikes.remove(user)
        else:
            # Agar like par tha, toh pehle like hatao
            confession.likes.remove(user)
            confession.dislikes.add(user)

    # Partial HTML fragment render karein HTMX response ke liye
    return render(request, 'confessions/partials/like_dislike_buttons.html', {
        'confession': confession
    })



@login_required
def create_hub_post(request, hub_slug):
    """Specific Hub ke andar post create karne ke liye view"""
    hub = get_object_or_404(Hub, slug=hub_slug)

    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        is_anon = request.POST.get('is_anonymous') == 'on'

        # 🟢 Post is fixed Hub ke sath create hoga
        post = Post.objects.create(
            hub=hub,
            author=None if is_anon else request.user,
            is_anonymous=is_anon,
            title=title,
            content=content,
        )

        # Images upload handling
        images = request.FILES.getlist('images')
        for img in images:
            PostImage.objects.create(post=post, image=img)

        # Code snippets handling
        titles = request.POST.getlist('code_titles[]')
        languages = request.POST.getlist('code_languages[]')
        codes = request.POST.getlist('codes[]')

        for title_val, lang_val, code_content in zip(titles, languages, codes):
            if code_content and code_content.strip():
                PostCodeSnippet.objects.create(
                    post=post,
                    title=title_val.strip() if title_val.strip() else 'snippet.txt',
                    language=lang_val.strip() if lang_val.strip() else 'javascript',
                    code=code_content.strip()
                )

        # HTMX Response (Newly created post card return karein)
        if request.headers.get('HX-Request'):
            return render(request, 'hubs/partials/post_card.html', {'post': post})

        return render(request, 'posts/partials/hub_details.html', {'post': post})

    return HttpResponse(status=400)