from django.db import models
from django.contrib.auth.models import User

class MentorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='mentor_profile')
    job_title = models.CharField(max_length=100, help_text="e.g. SDE-1 @ Google, Frontend Engineer")
    company_or_college = models.CharField(max_length=100, help_text="e.g. Amazon, Pass-out 2025")
    experience_years = models.PositiveIntegerField(default=1)
    expertise_skills = models.CharField(max_length=255, help_text="e.g. Django, React, System Design, DSA")
    bio = models.TextField(blank=True, help_text="Brief about how you can help juniors")
    linkedin_url = models.URLField(blank=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.job_title})"


class MentorshipRequest(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    )

    mentee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_mentorship_requests')
    mentor = models.ForeignKey(MentorProfile, on_delete=models.CASCADE, related_name='received_requests')
    topic = models.CharField(max_length=150, help_text="e.g., Resume Review, MERN Stack Guidance, Career Roadmap")
    message = models.TextField(help_text="Introduce yourself and ask your specific questions")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request by {self.mentee.username} to {self.mentor.user.username} [{self.status}]"