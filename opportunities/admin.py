from django.contrib import admin
from .models import Gig, StudyBuddyPost, OpportunityEvent
# Register your models here.

@admin.register(Gig)
class GigAdmin(admin.ModelAdmin):
    list_display = ('title', 'posted_by', 'gig_type', 'stipend_or_pay', 'duration', 'skills_required', 'description', 'apply_link_or_email', 'is_active', 'created_at')

@admin.register(StudyBuddyPost)
class StudyBuddyPostAdmin(admin.ModelAdmin):
    list_display = ('user', 'target_event', 'note', 'contact_handle', 'created_at')

@admin.register(OpportunityEvent)
class OpportunityEventAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'organizer_or_body', 'event_date_or_deadline', 'mode', 'official_link', 'description', 'is_active', 'created_at')
