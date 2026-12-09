from django.urls import path
from . import views

urlpatterns = [
    path('opportunities/', views.opportunities_hub, name='opportunities_hub'),
    path('opportunities/event/<int:event_id>/buddies/', views.add_study_buddy, name='event_buddies'),
]