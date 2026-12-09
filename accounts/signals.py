from django.db.models.signals import post_save
from django.dispatch import receiver
from posts.models import Post
from hubs.models import Hub
from .models import Badge

# 1. Post Count Badge Rule (e.g. 5 Posts = "🔥 Active Contributor")
@receiver(post_save, sender=Post)
def assign_post_milestone_badge(sender, instance, created, **kwargs):
    if created:
        user = instance.author
        profile = getattr(user, 'profile', None)
        if profile:
            post_count = Post.objects.filter(author=user).count()
            if post_count >= 5:
                badge, _ = Badge.objects.get_or_create(
                    name="Active Contributor",
                    defaults={
                        'icon': '🔥',
                        'description': 'Created 5+ posts',
                        'badge_style': 'bg-rose-500/20 text-rose-300 border-rose-500/30'
                    }
                )
                profile.badges.add(badge)

# 2. Hub Creator Badge Rule ("👑 Hub Pioneer")
@receiver(post_save, sender=Hub)
def assign_hub_creator_badge(sender, instance, created, **kwargs):
    if created and instance.creator:
        profile = getattr(instance.creator, 'profile', None)
        if profile:
            badge, _ = Badge.objects.get_or_create(
                name="Hub Pioneer",
                defaults={
                    'icon': '👑',
                    'description': 'Created a community hub',
                    'badge_style': 'bg-amber-500/20 text-amber-300 border-amber-500/30'
                }
            )
            profile.badges.add(badge)