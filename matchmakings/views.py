
# Create your views here.
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from .models import MatchAction, BuddyMatch, BuddyProfile
from .utils import calculate_match_score

@login_required
def buddy_deck(request):
    """Buddy Finder main feed page"""
    # Un users ko filter out karein jin par action already liya ja chuka hai ya self hain

    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()
    profiles = BuddyProfile.objects.exclude(user=request.user)
    if query:
        profiles = profiles.filter(
            Q(skills__icontains=query) |
            Q(bio__icontains=query)          
            

        )
    if category:
        profiles = profiles.filter(looking_for=category)
    
       

    acted_user_ids = MatchAction.objects.filter(from_user=request.user).values_list('to_user_id', flat=True)
    
    potential_buddies = User.objects.exclude(id=request.user.id).exclude(id__in=acted_user_ids)
    
    next_buddy = potential_buddies.all()
    score = calculate_match_score(request.user, next_buddy) if next_buddy else 0

    context = {
        'selected_category': category,
        'profiles': profiles,
        'search_query': query,
        'candidate': next_buddy,
        'score': score,
        'has_more': potential_buddies.count() > 1
    }
    return render(request, 'matchmaking/buddy_deck.html', context)


@login_required
def match_action(request, target_user_id, action_type):
    """HTMX Endpoint: Like ya Pass execute karne ke liye"""
    target_user = get_object_or_404(User, id=target_user_id)
    
    # Save Action
    MatchAction.objects.update_or_create(
        from_user=request.user,
        to_user=target_user,
        defaults={'action': action_type}
    )

    is_mutual_match = False
    # Check agar target user ne bhi logged in user ko LIKE kiya hai
    if action_type == 'like':
        reciprocal = MatchAction.objects.filter(from_user=target_user, to_user=request.user, action='like').exists()
        if reciprocal:
            is_mutual_match = True
            score = calculate_match_score(request.user, target_user)
            BuddyMatch.objects.get_or_create(
                user1=min(request.user, target_user, key=lambda u: u.id),
                user2=max(request.user, target_user, key=lambda u: u.id),
                defaults={'compatibility_score': score}
            )

    # Next candidate fetch karein
    acted_user_ids = MatchAction.objects.filter(from_user=request.user).values_list('to_user_id', flat=True)
    next_buddy = User.objects.exclude(id=request.user.id).exclude(id__in=acted_user_ids).first()
    next_score = calculate_match_score(request.user, next_buddy) if next_buddy else 0

    context = {
        'candidate': next_buddy,
        'score': next_score,
        'matched_user': target_user if is_mutual_match else None
    }
    return render(request, 'matchmaking/partials/buddy_card.html', context)

@login_required
def my_matches(request):
    """User ke confirmed matches list view"""
    matches = BuddyMatch.objects.filter(Q(user1=request.user) | Q(user2=request.user))
    
    match_data = []
    for m in matches:
        buddy = m.user2 if m.user1 == request.user else m.user1
        match_data.append({
            'buddy': buddy,
            'score': m.compatibility_score,
            'matched_at': m.created_at
        })

    return render(request, 'matchmaking/my_matches.html', {'matches': match_data})