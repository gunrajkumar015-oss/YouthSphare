from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Poll, PollOption, Vote

@login_required
def daily_polls_feed(request):
    """
    Renders daily micro-polls with optional category filtering.
    """
    category = request.GET.get('category', '').strip()
    polls = Poll.objects.filter(is_active=True).order_by('-created_at')

    if category:
        polls = polls.filter(category=category)

    # Pre-fetch poll IDs user has already voted on
    user_voted_poll_ids = Vote.objects.filter(user=request.user).values_list('poll_id', flat=True)

    context = {
        'polls': polls,
        'user_voted_poll_ids': user_voted_poll_ids,
        'selected_category': category,
    }
    return render(request, 'polls/daily_polls.html', context)


@login_required
def vote_poll(request, poll_id, option_id):
    """
    HTMX Endpoint: Records user vote and returns live percentage results.
    """
    poll = get_object_or_404(Poll, id=poll_id)
    option = get_object_or_404(PollOption, id=option_id, poll=poll)

    # Register vote if not already voted
    Vote.objects.get_or_create(
        user=request.user,
        poll=poll,
        defaults={'option': option}
    )

    context = {
        'poll': poll,
        'user_voted': True,
        'user_voted_poll_ids': [poll.id],
    }
    return render(request, 'polls/partials/poll_card.html', context)

@login_required
def create_poll(request):
    """HTMX Endpoint: Naya poll create karne ke liye"""
    if request.method == 'POST':
        question = request.POST.get('question', '').strip()
        category = request.POST.get('category', 'tech') # Default 'tech' ya jo aapka default ho
        options = request.POST.getlist('options[]')

        # Check agar question hai aur kam se kam 2 options bhare gaye hain
        valid_options = [opt.strip() for opt in options if opt.strip()]
        
        if question and len(valid_options) >= 2:
            # Poll create karein
            poll = Poll.objects.create(
                question=question,
                category=category,
                is_active=True
            )
            
            # Saare options ko database mein save karein
            for opt_text in valid_options:
                PollOption.objects.create(poll=poll, option_text=opt_text)

            # Naya poll card banakar wapas bhej dein taaki UI update ho jaye
            context = {
                'poll': poll,
                'poll_categories' : Poll.CATEGORY_CHOICES,
                'user_voted_poll_ids': [], # Naya poll hai toh user ne abhi vote nahi kiya hoga
                'user_voted': False
            }
            return render(request, 'polls/partials/poll_card.html', context)
            
    return HttpResponse("Invalid Request", status=400)