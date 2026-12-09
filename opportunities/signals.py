from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Gig
from accounts.models import Badge

@receiver(post_save, sender=Gig)
def assign_opportunity_poster_badge(sender, instance, created, **kwargs):
    if created:
        profile = getattr(instance.posted_by, 'profile', None)
        if profile:
            badge, _ = Badge.objects.get_or_create(
                name="Opportunity Creator",
                defaults={
                    'icon': '💼',
                    'description': 'Posted a micro-internship or project gig',
                    'badge_style': 'bg-emerald-500/20 text-emerald-300 border-emerald-500/30'
                }
            )
            profile.badges.add(badge)