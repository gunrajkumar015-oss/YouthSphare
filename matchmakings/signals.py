from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import BuddyProfile
from accounts.models import Badge

@receiver(post_save, sender=BuddyProfile)
def assign_connector_badge(sender, instance, created, **kwargs):
    if created:
        profile = getattr(instance.user, 'profile', None)
        if profile:
            badge, _ = Badge.objects.get_or_create(
                name="Super Connector",
                defaults={
                    'icon': '🤝',
                    'description': 'Listed active study/project partner profile',
                    'badge_style': 'bg-purple-500/20 text-purple-300 border-purple-500/30'
                }
            )
            profile.badges.add(badge)