from django.db import models
from django.contrib.auth.models import User
import os
# Create your models here.


class Resource(models.Model):
    RESOURCE_TYPES = (
        ('notes', '📚 Notes & PDF'),
        ('roadmap', '🗺️ Career Roadmap'),
        ('project_idea', '💡 Project Idea'),
        ('playlist', '▶️ YouTube Playlist'),
    )

    CATEGORY_CHOICES = (
        ('web_dev', 'Web Development (MERN / Django)'),
        ('ml_ai', 'Machine Learning & AI'),
        ('mobile_dev', 'Mobile Dev (Flutter / React Native)'),
        ('govt_exams', 'Govt Exams (SSC CHSL, UPSC, etc.)'),
        ('dsa', 'DSA & System Design'),
        ('other', 'Other Tech / Skills'),
    )

    title = models.CharField(max_length=200, help_text="e.g., Complete Tailwind CSS v4 Cheatsheet or Django MERN Roadmap")
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shared_resources')
    resource_type = models.CharField(max_length=30, choices=RESOURCE_TYPES, default='notes')
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='web_dev')
    file = models.FileField(upload_to='resources/file', blank=True, null=True)
    description = models.TextField(help_text="Brief details about what this resource covers.")
    resource_url = models.URLField(help_text="Drive link, GitHub repo, or YouTube Playlist URL")
    
    # Upvotes / Bookmark system for high utility
    upvotes = models.ManyToManyField(User, related_name='upvoted_resources', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def total_upvotes(self):
        return self.upvotes.count()

    def __str__(self):
        return f"{self.title} [{self.get_resource_type_display()}]"

    def filename(self):
        """File ka original name return karta hai"""
        return os.path.basename(self.file.name) if self.file else ""

    def extension(self):
        """File extension return karta hai (e.g. pdf, zip, png)"""
        if self.file:
            name, ext = os.path.splitext(self.file.name)
            return ext.lower().replace('.', '')
        return ""