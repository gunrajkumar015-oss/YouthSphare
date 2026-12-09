from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Vote
from accounts.models import Badge

@receiver(post_save, sender=Vote)
def assign_voter_badge(sender, instance, created, **kwargs):
    if created:
        user = instance.user
        profile = getattr(user, 'profile', None)
        if profile:
            voted_count = Vote.objects.filter(user=user).count()
            if voted_count >= 5:
                badge, _ = Badge.objects.get_or_create(
                    name="Opinion Leader",
                    defaults={
                        'icon': '🗳️',
                        'description': 'Participated in 5+ Daily Micro-Polls',
                        'badge_style': 'bg-cyan-500/20 text-cyan-300 border-cyan-500/30'
                    }
                )
                profile.badges.add(badge)