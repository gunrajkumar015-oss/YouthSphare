from django.urls import path
from . import views

urlpatterns = [
    path('', views.daily_polls_feed, name='daily_polls_feed'),
    path('<int:poll_id>/vote/<int:option_id>/', views.vote_poll, name='vote_poll'),
    path('create/', views.create_poll, name='create_poll'),
]