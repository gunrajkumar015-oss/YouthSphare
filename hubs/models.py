from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

# Create your models here.

class Hub(models.Model):
    name = models.CharField(max_length=50, unique=True)  # e.g., "tech-dev", "ssc-prep"
    slug = models.SlugField(unique=True,)
    description = models.TextField()
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_hubs', default=True)
    icon = models.ImageField(upload_to='hub_icons/', blank=True)
    is_anonymous_allowed = models.BooleanField(default=False)
    members = models.ManyToManyField(User, related_name='joined_hubs', blank=True,)

    def save(self, *args, **kwargs):
        if not self.slug:
            original_slug = slugify(self.name)
            slug = original_slug
            count = 1
            while Hub.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{original_slug}-{count}"
                count += 1
            self.slug = slug

        super().save(*args, **kwargs) 

    def __str__(self):
        return self.name

    def is_admin(self, user):
        """Helper method to check if user is admin/creator"""
        return self.creator == user or user.is_staff       


class Confession(models.Model):
    CATEGORY_CHOICES = [
        ('COLLEGE', '🎓 College & Exam Stress'),
        ('CAREER', '💼 Career Anxiety & Placements'),
        ('RELATIONSHIPS', '💬 Relationships & Social Life'),
        ('VENT', '🤐 General Venting'),
    ]

    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='VENT')
    content = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    # 👍 Like & 👎 Dislike Many-to-Many Relationships
    likes = models.ManyToManyField(User, related_name='liked_confessions', blank=True)
    dislikes = models.ManyToManyField(User, related_name='disliked_confessions', blank=True)

    def total_likes(self):
        return self.likes.count()

    def total_dislikes(self):
        return self.dislikes.count()

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Confession #{self.id} [{self.category}]"