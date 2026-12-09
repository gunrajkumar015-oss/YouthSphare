from django.contrib import admin
from .models import MentorProfile, MentorshipRequest
# Register your models here.

@admin.register(MentorProfile)
class MentorProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'job_title', 'company_or_college', 'experience_years', 'expertise_skills', 'bio', 'linkedin_url', 'is_available', 'created_at')


@admin.register(MentorshipRequest)
class MentorshipRequestAdmin(admin.ModelAdmin):
    list_display = ('mentee', 'mentor', 'topic', 'message', 'status', 'created_at')
