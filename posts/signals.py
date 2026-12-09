# signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from posts.models import Post
from accounts.models import Badge

@receiver(post_save, sender=Post)
def check_and_assign_badge(sender, instance, created, **kwargs):
    if created:
        user = instance.author
        user_post_count = Post.objects.filter(author=user).count()

        # Agar user ke 10 posts ho gaye, toh automatic badge do
        if user_post_count >= 10:
            badge, _ = Badge.objects.get_or_create(
                name="Top Contributor",
                defaults={'icon': '🔥', 'badge_style': 'bg-rose-500/20 text-rose-300 border-rose-500/30'}
            )
            user.profile.badges.add(badge) # Badge user profile mein jud gaya