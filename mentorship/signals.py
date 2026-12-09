# mentorship/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import MentorProfile
from accounts.models import Badge

@receiver(post_save, sender=MentorProfile)
def assign_mentor_badge(sender, instance, created, **kwargs):
    if created:
        profile = getattr(instance.user, 'profile', None)
        if profile:
            badge, _ = Badge.objects.get_or_create(
                name="Senior Guide",
                defaults={
                    'icon': '🎓',
                    'description': 'Verified Senior Mentor',
                    'badge_style': 'bg-amber-500/20 text-amber-300 border-amber-500/30'
                }
            )
            profile.badges.add(badge)