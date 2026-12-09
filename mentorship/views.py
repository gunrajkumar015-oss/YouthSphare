from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import MentorProfile, MentorshipRequest

@login_required
def mentor_list(request):
    """
    Mentors listing with optional skill filtering.
    """
    mentors = MentorProfile.objects.filter(is_available=True).select_related('user')
    
    skill = request.GET.get('skill', '').strip()
    if skill:
        mentors = mentors.filter(expertise_skills__icontains=skill)

    # Already requested mentor IDs by the current user
    requested_mentor_ids = MentorshipRequest.objects.filter(
        mentee=request.user
    ).values_list('mentor_id', flat=True)

    context = {
        'mentors': mentors,
        'requested_mentor_ids': requested_mentor_ids,
        'selected_skill': skill,
    }
    return render(request, 'mentorship/mentor_list.html', context)


@login_required
def request_mentorship(request, mentor_id):
    """
    HTMX Endpoint: Send mentorship request to a senior.
    """
    mentor = get_object_or_404(MentorProfile, id=mentor_id)

    # Self mentorship prevention
    if mentor.user == request.user:
        return HttpResponse('<span class="text-xs text-rose-400 font-bold">You cannot mentor yourself!</span>')

    if request.method == 'POST':
        topic = request.POST.get('topic', 'Career Guidance')
        message = request.POST.get('message', 'Hi, I need guidance regarding my career roadmap.')

        MentorshipRequest.objects.get_or_create(
            mentee=request.user,
            mentor=mentor,
            defaults={'topic': topic, 'message': message}
        )

        # HTMX partial return after successful request
        return render(request, 'mentorship/partials/request_sent_badge.html')

    return render(request, 'mentorship/partials/request_modal.html', {'mentor': mentor})