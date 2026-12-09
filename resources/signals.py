from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Resource
from accounts.models import Badge

@receiver(post_save, sender=Resource)
def assign_resource_contributor_badge(sender, instance, created, **kwargs):
    if created:
        user = instance.posted_by
        profile = getattr(user, 'profile', None)
        if profile:
            user_resource_count = Resource.objects.filter(posted_by=user).count()
            if user_resource_count >= 3:
                badge, _ = Badge.objects.get_or_create(
                    name="Knowledge Guru",
                    defaults={
                        'icon': '📚',
                        'description': 'Shared 3+ quality learning resources',
                        'badge_style': 'bg-indigo-500/20 text-indigo-300 border-indigo-500/30'
                    }
                )
                profile.badges.add(badge)