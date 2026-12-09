from django.urls import path
from . import views

urlpatterns = [
    path('', views.hub_list, name='hub_list'),    
    path('create/', views.create_hub, name='create_hub'),
    path('confession/', views.confession_feed, name='confession_feed'),
    path('confession/create/', views.create_confession, name='create_confession'), 
    path('<slug:slug>/', views.hub_detail, name='hub_detail'),
    path('hubs/<slug:slug>/post/<int:post_id>/delete/', views.delete_hub_post, name='delete_hub_post'),
    path('hubs/<slug:slug>/member/<int:member_id>/remove/', views.remove_hub_member, name='remove_hub_member'),
    path('hubs/<slug:hub_slug>/create-post/', views.create_hub_post, name='create_hub_post'),
    path('<slug:slug>/toggle/', views.toggle_hub_membership, name='toggle_hub'),
    path('confession/<int:pk>/react/', views.toggle_like_dislike, name='toggle_like_dislike'),
]