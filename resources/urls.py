from django.urls import path
from . import views

urlpatterns = [
    path('resources/', views.resource_hub, name='resource_hub'),
    path('resources/share/', views.share_resource, name='share_resource'),
    path('resources/<int:resource_id>/upvote/', views.toggle_upvote, name='toggle_resource_upvote'),
]