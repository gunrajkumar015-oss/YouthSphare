from django.contrib import admin
from .models import BuddyProfile, BuddyMatch, MatchAction
# Register your models here.


@admin.register(BuddyProfile)
class BuddyProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'looking_for', 'bio', 'skills', 'avatar')

@admin.register(BuddyMatch)
class BuddyMatchAdmin(admin.ModelAdmin):
    list_display = ('user1', 'user2', 'compatibility_score')

    
@admin.register(MatchAction)
class MatchActionAdmin(admin.ModelAdmin):
    list_display = ('from_user', 'to_user', 'action')