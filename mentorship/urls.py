from django.urls import path
from . import views

urlpatterns = [
    path('mentors/', views.mentor_list, name='mentor_list'),
    path('mentors/<int:mentor_id>/request/', views.request_mentorship, name='request_mentorship'),
]