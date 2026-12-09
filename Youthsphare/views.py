from django.shortcuts import render, redirect, get_object_or_404
from users.models import Profile
from django.contrib.auth.models import User

def homepage(request):
    if request.user.is_authenticated:
        return redirect('feed_index') # Agar logged in hai toh feed page par bhej do
    else:
        return redirect('login')

def profile_detail(request, username):
    """Public Profile Showcase View"""
    #profile = get_object_or_404(Profile, user__username=username)
    user_obj = get_object_or_404(User, username=username)
        
        # 🛡️ Safe Fallback: Check karega aur missing profile ko handle kar lega
    profile, created = Profile.objects.get_or_create(user=user_obj)
    user_posts = profile.user.posts.all().order_by('-created_at')[:5]

    context = {
        'profile': profile,
        'user_posts': user_posts,
    }
    return render(request, 'users/profile.html', context)

