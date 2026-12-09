from django.urls import path
from . import views

urlpatterns = [
    path('', views.feed_index, name='feed_index'),
    path('create/', views.create_post, name='create_post'),
    path('<int:pk>/', views.post_detail, name='post_detail'),
    path('<int:pk>/comment/', views.add_comment, name='add_comment'),
    path('<int:pk>/react/', views.toggle_post_like_dislike, name='toggle_post_like_dislike'),

]