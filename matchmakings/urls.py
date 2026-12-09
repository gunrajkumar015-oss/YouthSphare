from django.urls import path
from . import views

urlpatterns = [   
    path('deck/', views.buddy_deck, name='buddy_deck'),
    path('action/<int:target_user_id>/<str:action_type>/', views.match_action, name='match_action'),
    path('my-matches/', views.my_matches, name='my_matches'),
]
