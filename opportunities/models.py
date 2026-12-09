from django.db import models
from django.contrib.auth.models import User

# Create your models here.


# 1. Micro-Internship & Freelance Board
class Gig(models.Model):
    GIG_TYPES = (
        ('micro_internship', 'Micro-Internship'),
        ('freelance', 'Freelance Project'),
        ('campus_gig', 'Campus Gig / Project'),
    )

    title = models.CharField(max_length=150, help_text="e.g. Build MERN Frontend Page, Django Bug Fix")
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posted_gigs')
    gig_type = models.CharField(max_length=30, choices=GIG_TYPES, default='freelance')
    stipend_or_pay = models.CharField(max_length=50, help_text="e.g. ₹2,000 / Fixed or ₹5,000/mo")
    duration = models.CharField(max_length=50, help_text="e.g. 1 Week, Flexible, 1 Month")
    skills_required = models.CharField(max_length=255, help_text="e.g. React, Tailwind CSS v4, Django")
    description = models.TextField()
    apply_link_or_email = models.CharField(max_length=255, help_text="URL or Contact Email")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} [{self.get_gig_type_display()}]"


# 2. Hackathons, Contests & Government Exams
class OpportunityEvent(models.Model):
    CATEGORY_CHOICES = (
        ('hackathon', 'Hackathon / Coding Contest'),
        ('exam', 'Govt Exam / Notification'),
        ('contest', 'Design / Tech Competition'),
    )

    title = models.CharField(max_length=200, help_text="e.g. Smart India Hackathon, SSC CHSL 2026, GATE")
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='hackathon')
    organizer_or_body = models.CharField(max_length=100, help_text="e.g. AICTE, SSC, Unstop, IIT Kanpur")
    event_date_or_deadline = models.DateField()
    mode = models.CharField(max_length=30, default="Online", help_text="e.g. Online, Offline (Lucknow/Delhi)")
    official_link = models.URLField()
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"


# 3. Exam / Event Study-Buddy Grouping
class StudyBuddyPost(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='study_buddy_requests')
    target_event = models.ForeignKey(OpportunityEvent, on_delete=models.CASCADE, related_name='buddy_requests')
    note = models.TextField(help_text="e.g. Looking for a MERN dev for SIH or SSC CHSL prep buddy.")
    contact_handle = models.CharField(max_length=100, help_text="Telegram/Discord handle or Phone/WhatsApp")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} looking for buddy in {self.target_event.title}"