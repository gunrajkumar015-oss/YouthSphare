from django.contrib import admin
from .models import Resource
# Register your models here.

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'posted_by', 'resource_type', 'category', 'description','file', 'resource_url', 'created_at')
