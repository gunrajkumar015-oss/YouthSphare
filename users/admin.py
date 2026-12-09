from django.contrib import admin
from .models import Profile
# Register your models here.

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'bio', 'avatar', 'banner', 'github_link', 'website_link', 'primary_skills', 'twitter_link', 'karma_points',
                    'phone_number', 'dob', 'address', 'city', 'state',
                    'highest_qualification', 'degree', 'course', 'institution', 'graduation_year', 'certificates',
                    'occupation', 'skills', 'other_work')
    filter_horizontal = ('badges',) 
