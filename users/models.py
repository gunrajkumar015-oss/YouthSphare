from django.db import models
from django.contrib.auth.models import User
from accounts.models import Badge
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(max_length=300, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    banner = models.ImageField(upload_to='banners/', blank=True, null=True)
    
    # Links & Skills
    github_link = models.URLField(blank=True)
    twitter_link = models.URLField(max_length=200, blank=True, null=True)
    website_link = models.URLField(blank=True)
    primary_skills = models.JSONField(default=list, blank=True)  # e.g. ["MERN", "Tailwind", "SSC Prep"]
    badges = models.ManyToManyField(Badge, blank=True, related_name='users') # e.g. ["Code Ninja", "Top Contributor"]
    # Gamification
    karma_points = models.IntegerField(default=0)
      
    # Preferences / Settings
    email_notifications = models.BooleanField(default=True)
    is_private = models.BooleanField(default=False)

    # Personal Details
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)

    # 🎓 Education & Study Information
    highest_qualification = models.CharField(max_length=100, blank=True, null=True) # e.g. Graduation, Post-Graduation
    degree = models.CharField(max_length=100, blank=True, null=True)              # e.g. B.Tech, BCA, B.Sc
    course = models.CharField(max_length=100, blank=True, null=True)              # e.g. Computer Science, Mechanical
    institution = models.CharField(max_length=200, blank=True, null=True)         # School / College / University
    graduation_year = models.IntegerField(blank=True, null=True)                 # Passing Year
    certificates = models.TextField(blank=True, null=True)                       # Other certificates (Separated by comma or new line)

    # 💼 Work & Profession (Other Work)
    occupation = models.CharField(max_length=100, blank=True, null=True)         # e.g. Full-Stack Developer, Student, Freelancer
    skills = models.CharField(max_length=255, blank=True, null=True)             # e.g. Django, React, Python
    other_work = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        # User update hone par profile save rakhega
        if hasattr(instance, 'profile'):
            instance.profile.save()    