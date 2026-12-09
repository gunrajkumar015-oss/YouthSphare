from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile
from django.contrib.auth.models import User

# Create your views here.

@login_required
def user_details_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        # First Name & Last Name (User model)
        request.user.first_name = request.POST.get('first_name', '').strip()
        request.user.last_name = request.POST.get('last_name', '').strip()
        request.user.save()

        # Personal Info
        profile.phone_number = request.POST.get('phone_number', '').strip()
        
        dob_val = request.POST.get('dob')
        profile.dob = dob_val if dob_val else None

        profile.address = request.POST.get('address', '').strip()
        profile.city = request.POST.get('city', '').strip()
        profile.state = request.POST.get('state', '').strip()

        # Education Info
        profile.highest_qualification = request.POST.get('highest_qualification', '').strip()
        profile.degree = request.POST.get('degree', '').strip()
        profile.course = request.POST.get('course', '').strip()
        profile.institution = request.POST.get('institution', '').strip()
        
        grad_year = request.POST.get('graduation_year')
        profile.graduation_year = int(grad_year) if grad_year and grad_year.isdigit() else None
        
        profile.certificates = request.POST.get('certificates', '').strip()

        # Work & Skill Info
        profile.occupation = request.POST.get('occupation', '').strip()
        profile.skills = request.POST.get('skills', '').strip()
        profile.other_work = request.POST.get('other_work', '').strip()

        profile.save()
        messages.success(request, "Aapki profile details successfully save ho gayi hain!")
        return redirect('user_details')

    return render(request, 'users/user_details.html', {'profile': profile})

@login_required
def profile_edit(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        # 1. Update User Model (Basic Details)
        request.user.first_name = request.POST.get('first_name', '').strip()
        request.user.last_name = request.POST.get('last_name', '').strip()
        request.user.save()

        # 2. Update Avatar (If uploaded)
        if 'avatar' in request.FILES:
            profile.avatar = request.FILES['avatar']
        if 'banner' in request.FILES:
            profile.banner = request.FILES['banner']    

        # 3. Personal & Contact Info
        profile.bio = request.POST.get('bio', '').strip()
        profile.phone_number = request.POST.get('phone_number', '').strip()
        
        dob_val = request.POST.get('dob')
        profile.dob = dob_val if dob_val else None

        profile.address = request.POST.get('address', '').strip()
        profile.city = request.POST.get('city', '').strip()
        profile.state = request.POST.get('state', '').strip()

        # 4. Education & Academic Details
        profile.highest_qualification = request.POST.get('highest_qualification', '').strip()
        profile.degree = request.POST.get('degree', '').strip()
        profile.course = request.POST.get('course', '').strip()
        profile.institution = request.POST.get('institution', '').strip()
        
        grad_year = request.POST.get('graduation_year')
        profile.graduation_year = int(grad_year) if grad_year and grad_year.isdigit() else None
        profile.certificates = request.POST.get('certificates', '').strip()

        # 5. Work, Skills & Social Links
        profile.occupation = request.POST.get('occupation', '').strip()
        profile.skills = request.POST.get('skills', '').strip()
        profile.other_work = request.POST.get('other_work', '').strip()
        profile.github_link = request.POST.get('github_link', '').strip()
        profile.twitter_link = request.POST.get('twitter_link', '').strip()
        profile.website_link = request.POST.get('website_link', '').strip()

        profile.save()
        messages.success(request, "Profile successfully update ho gayi hai!")
        return redirect('profile_edit')

    return render(request, 'users/edit_profile.html', {'profile': profile})

           

def leaderboard_view(request):
    top_devs = Profile.objects.select_related('user').order_by('-karma_points')[:20]
    return render(request, 'users/leaderboard.html', {'top_devs': top_devs})