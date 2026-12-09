from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class BuddyProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='buddy_profile')
    bio = models.TextField(max_length=300, blank=True)
    skills = models.CharField(max_length=255, help_text="Comma-separated: Python, React, ML")
    looking_for = models.CharField(max_length=255, help_text="Comma-separated: Django, Frontend")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def get_skills_list(self):
        return [s.strip().lower() for s in self.skills.split(',') if s.strip()]

    def get_looking_for_list(self):
        return [l.strip().lower() for l in self.looking_for.split(',') if l.strip()]

class MatchAction(models.Model):
    ACTION_CHOICES = [('like', 'Like'), ('pass', 'Pass')]
    
    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_actions')
    to_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_actions')
    action = models.CharField(max_length=10, choices=ACTION_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('from_user', 'to_user')

class BuddyMatch(models.Model):
    user1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='matches_as_user1')
    user2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='matches_as_user2')
    compatibility_score = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user1', 'user2')    
