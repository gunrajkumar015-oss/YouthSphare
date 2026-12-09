from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Badge(models.Model):
    name = models.CharField(max_length=50) # e.g. "Full Stack Dev", "Top Contributor"
    icon = models.CharField(max_length=10, default="⭐") # Emoji ya icon string
    description = models.CharField(max_length=200, blank=True)
    # Tailwind custom styling class
    badge_style = models.CharField(
        max_length=200, 
        default="bg-purple-500/20 text-purple-300 border-purple-500/30",
        help_text="Tailwind CSS classes for bg, text, and border"
    )

    def __str__(self):
        return f"{self.icon} {self.name}"

