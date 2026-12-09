from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Gig, OpportunityEvent, StudyBuddyPost

# Create your views here.


@login_required
def opportunities_hub(request):
    """
    Main View: Shows Micro-Gigs, Hackathons, and Exam updates with filter support.
    """
    active_tab = request.GET.get('tab', 'gigs')
    gig_type = request.GET.get('gig_type', '').strip()
    event_cat = request.GET.get('category', '').strip()

    gigs = Gig.objects.filter(is_active=True).order_by('-created_at')
    if gig_type:
        gigs = gigs.filter(gig_type=gig_type)

    events = OpportunityEvent.objects.filter(is_active=True).order_by('event_date_or_deadline')
    if event_cat:
        events = events.filter(category=event_cat)

    context = {
        'gigs': gigs,
        'events': events,
        'active_tab': active_tab,
        'selected_gig_type': gig_type,
        'selected_cat': event_cat,
    }
    return render(request, 'opportunities/hub.html', context)


@login_required
def add_study_buddy(request, event_id):
    """
    HTMX Endpoint: Post a request for a Study/Hackathon Buddy.
    """
    event = get_object_or_404(OpportunityEvent, id=event_id)
    
    if request.method == 'POST':
        note = request.POST.get('note', '').strip()
        contact = request.POST.get('contact_handle', '').strip()

        if note and contact:
            StudyBuddyPost.objects.create(
                user=request.user,
                target_event=event,
                note=note,
                contact_handle=contact
            )
            
        buddies = StudyBuddyPost.objects.filter(target_event=event).order_by('-created_at')
        return render(request, 'opportunities/partials/buddy_list.html', {'buddies': buddies, 'event': event})

    buddies = StudyBuddyPost.objects.filter(target_event=event).order_by('-created_at')
    return render(request, 'opportunities/partials/buddy_modal.html', {'event': event, 'buddies': buddies})