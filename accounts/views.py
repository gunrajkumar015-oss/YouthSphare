from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from users.models import Profile
import random 
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.mail import send_mail  
# Create your views here.


# --- STEP 1: Enter Email & Send OTP ---
def register_step1_email(request):
    if request.method == 'POST':
        email = request.POST.get('email').strip().lower()
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "Is email se already account bana hua hai.")
            return render(request, 'accounts/register_step1.html')

        # 6-digit OTP Generate karo
        otp = str(random.randint(100000, 999999))
        
        # Session me store karo
        request.session['reg_email'] = email
        request.session['reg_otp'] = otp
        request.session['is_email_verified'] = False

        # Email bhejo
        send_mail(
            subject="Your Verification OTP - YouthSphere",
            message=f"Aapka OTP hai: {otp}. Yeh 10 minute tak valid hai.",
            from_email="noreply@youthsphere.com",
            recipient_list=[email],
            fail_silently=False,
        )

        return redirect('register_step2_otp')

    return render(request, 'accounts/register_step1.html')


# --- STEP 2: Verify OTP ---
def register_step2_otp(request):
    email = request.session.get('reg_email')
    
    # Agar direct link se aaya bina email daale:
    if not email:
        return redirect('register_step1')

    if request.method == 'POST':
        entered_otp = request.POST.get('otp').strip()
        session_otp = request.session.get('reg_otp')

        if entered_otp == session_otp:
            request.session['is_email_verified'] = True
            return redirect('register_step3_details')
        else:
            messages.error(request, "Invalid OTP! Wapas try karein.")

    return render(request, 'accounts/register_step2.html', {'email': email})


# --- STEP 3: Username & Password Creation ---
def register_step3_details(request):
    email = request.session.get('reg_email')
    is_verified = request.session.get('is_email_verified')

    # Security Check: Jab tak OTP verify na ho, yeh page open na ho
    if not email or not is_verified:
        messages.error(request, "Pehle email verify kijiye.")
        return redirect('register_step1')

    if request.method == 'POST':
        username = request.POST.get('username').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken! Dusra try karein.")
            return render(request, 'accounts/register_step3.html')

        if password != confirm_password:
            messages.error(request, "Passwords match nahi kar rahe!")
            return render(request, 'accounts/register_step3.html')

        # Create Final User
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        # Session clean karo
        del request.session['reg_email']
        del request.session['reg_otp']
        del request.session['is_email_verified']

        # Auto Login after registration
        login(request, user)
        messages.success(request, f"Welcome to DevConnect, @{user.username}! 🚀")
        return redirect('feed_index')  # Ya jo bhi feed page ho

    return render(request, 'accounts/register_step3.html', {'email': email})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('feed_index')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, @{username}!")
                return redirect('feed_index')
        messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})




# --- STEP 1: Email dalo & Send OTP ---
def forgot_password_step1(request):
    if request.method == 'POST':
        email = request.POST.get('email').strip().lower()
        
        try:
            user = User.objects.get(email=email)
            otp = str(random.randint(100000, 999999))
            
            # Session me Store
            request.session['reset_email'] = email
            request.session['reset_otp'] = otp
            request.session['is_reset_verified'] = False

            send_mail(
                subject="Password Reset OTP - YouthSphere",
                message=f"Aapka Password Reset OTP hai: {otp}. Kise ke sath share na karein.",
                from_email="noreply@youthsphere.com",
                recipient_list=[email],
                fail_silently=False,
            )
            return redirect('forgot_password_step2')

        except User.DoesNotExist:
            messages.error(request, "Is email se koi account registered nahi hai.")

    return render(request, 'accounts/forgot_step1.html')


# --- STEP 2: Verify OTP ---
def forgot_password_step2(request):
    email = request.session.get('reset_email')
    if not email:
        return redirect('forgot_password_step1')

    if request.method == 'POST':
        entered_otp = request.POST.get('otp').strip()
        session_otp = request.session.get('reset_otp')

        if entered_otp == session_otp:
            request.session['is_reset_verified'] = True
            return redirect('forgot_password_step3')
        else:
            messages.error(request, "Invalid OTP! Wapas check kijiye.")

    return render(request, 'accounts/forgot_step2.html', {'email': email})


# --- STEP 3: Naya Password Set Karo ---
def forgot_password_step3(request):
    email = request.session.get('reset_email')
    is_verified = request.session.get('is_reset_verified')

    if not email or not is_verified:
        return redirect('forgot_password_step1')

    if request.method == 'POST':
        new_password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if new_password != confirm_password:
            messages.error(request, "Passwords match nahi kar rahe!")
            return render(request, 'accounts/forgot_step3.html')

        user = User.objects.get(email=email)
        user.set_password(new_password)
        user.save()

        # Clean Sessions
        del request.session['reset_email']
        del request.session['reset_otp']
        del request.session['is_reset_verified']

        messages.success(request, "Password successfully reset ho gaya! Ab login karein.")
        return redirect('login')

    return render(request, 'accounts/forgot_step3.html')

@login_required
def account_settings(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        action = request.POST.get('action')

        # --- ACTION 1: UPDATE PROFILE DETAILS ---
        if action == 'update_profile':
            request.user.first_name = request.POST.get('first_name', '').strip()
            request.user.last_name = request.POST.get('last_name', '').strip()
            request.user.save()

            profile.bio = request.POST.get('bio', '').strip()
            profile.github_link = request.POST.get('github_link', '').strip()
            profile.twitter_link = request.POST.get('twitter_link', '').strip()
            profile.website_link = request.POST.get('website_link', '').strip()
            
            if 'avatar' in request.FILES:
                profile.avatar = request.FILES['avatar']

            profile.save()
            messages.success(request, "Profile details updated successfully!")
            return redirect('account_settings')

        # --- ACTION 2: CHANGE PASSWORD ---
        elif action == 'change_password':
            password_form = PasswordChangeForm(request.user, request.POST)
            if password_form.is_valid():
                user = password_form.save()
                update_session_auth_hash(request, user)  # Keep user logged in
                messages.success(request, "Password updated successfully!")
                return redirect('account_settings')
            else:
                for error in password_form.errors.values():
                    messages.error(request, error[0])

        # --- ACTION 3: DELETE ACCOUNT ---
        elif action == 'delete_account':
            confirm_text = request.POST.get('confirm_text')
            if confirm_text == request.user.username:
                user = request.user
                logout(request)
                user.delete()
                messages.success(request, "Your account has been permanently deleted.")
                return redirect('register_step1')
            else:
                messages.error(request, "Username verification failed. Account not deleted.")

    password_form = PasswordChangeForm(request.user)
    return render(request, 'accounts/settings.html', {
        'profile': profile,
        'password_form': password_form
    })