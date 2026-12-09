from django.urls import path
from . import views

urlpatterns = [
    path('buddy_finder/', views.buddy_finder, name='buddy_finder'),
    path('chat/<str:username>/', views.dm_chat, name='dm_chat'),
]