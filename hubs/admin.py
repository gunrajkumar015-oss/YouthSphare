from django.contrib import admin
from .models import Hub, Confession

# Register your models here.

@admin.register(Hub)
class HubAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'description', 'creator', 'icon')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Confession)
class ConfessionAdmin(admin.ModelAdmin):
    list_display = ('category', 'content', 'total_likes', 'total_dislikes', 'created_at')
  