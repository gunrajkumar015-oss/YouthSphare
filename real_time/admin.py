from django.contrib import admin
from .models import ChatMessage, DirectMessage

# Register your models here.
@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('hub', 'sender', 'content', 'image', 'created_at')

@admin.register(DirectMessage)
class DirectMessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'recipient', 'content', 'media', 'is_read', 'created_at')
