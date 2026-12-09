from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('register/email/', views.register_step1_email, name='register_step1'),
    path('register/otp/', views.register_step2_otp, name='register_step2_otp'),
    path('register/details/', views.register_step3_details, name='register_step3_details'),
    # Forgot Password (OTP Flow)
    path('forgot-password/', views.forgot_password_step1, name='forgot_password_step1'),
    path('forgot-password/otp/', views.forgot_password_step2, name='forgot_password_step2'),
    path('forgot-password/reset/', views.forgot_password_step3, name='forgot_password_step3'),
    path('settings/', views.account_settings, name='account_settings'),
]
