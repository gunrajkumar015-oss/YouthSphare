from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import DirectMessage, ChatMessage
from matchmakings.models import BuddyProfile
from django.contrib.auth.models import User


# 1. Partner Finder View
@login_required
def buddy_finder(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()

    profiles = BuddyProfile.objects.filter(is_active=True).exclude(user=request.user)

    if query:
        profiles = profiles.filter(
            Q(skills__icontains=query) | Q(bio__icontains=query)
        )
    if category:
        profiles = profiles.filter(looking_for=category)

    context = {
        'profiles': profiles,
        'selected_category': category,
        'search_query': query,
    }
    return render(request, 'buddy/finder.html', context)

# 2. Direct Messaging View
@login_required
def dm_chat(request, username):
    other_user = get_object_or_404(User, username=username)
    msg = DirectMessage.objects.filter(
        (Q(sender=request.user, recipient=other_user) | Q(sender=other_user, recipient=request.user))
    )

    if request.method == 'POST':
        content = request.POST.get('content', '')
        media = request.FILES.get('media')
        if content or media:
            DirectMessage.objects.create(
                sender=request.user,
                recipient=other_user,
                content=content,
                media=media
            )
            
    context = {'other_user': other_user, 'msg': msg}
    return render(request, 'chat/dm.html', context)