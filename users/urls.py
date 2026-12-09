from django.urls import path
from . import views

urlpatterns = [
    path('leaderboard/', views.leaderboard_view, name='leaderboard'),
    path('edit/', views.profile_edit, name='profile_edit'),
    path('details/', views.user_details_view, name='user_details'),
]