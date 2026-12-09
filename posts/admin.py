from django.contrib import admin
from .models import Post, Comment, PostImage, PostCodeSnippet

# Register your models here.

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('hub', 'author', 'is_anonymous', 'title', 'content', 'total_likes', 'total_dislikes', 'created_at')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'author', 'parent', 'content', 'created_at')


@admin.register(PostImage)
class PostImageAdmin(admin.ModelAdmin):
    list_display = ('post', 'image')


@admin.register(PostCodeSnippet)
class PostCodeSnippetAdmin(admin.ModelAdmin):
    list_display = ('post', 'title', 'language', 'code')

