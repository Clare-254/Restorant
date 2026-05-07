from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import UserProfile

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('menu:food_list')
    else:
        form = UserCreationForm()
    
    return render(request, 'users/register.html', {'form': form})

@login_required
def profile(request):
    return render(request, 'users/profile.html')

@login_required
def edit_profile(request):
    if request.method == 'POST':
        profile = request.user.profile
        profile.phone_number = request.POST.get('phone_number', '')
        profile.address = request.POST.get('address', '')
        profile.city = request.POST.get('city', '')
        profile.postal_code = request.POST.get('postal_code', '')
        
        if 'profile_picture' in request.FILES:
            profile.profile_picture = request.FILES['profile_picture']
        
        profile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('users:profile')
    
    return render(request, 'users/edit_profile.html')

def custom_login(request):
    """
    Simple login view that redirects to Django's login
    """
    from django.contrib.auth.views import LoginView
    return LoginView.as_view(template_name='users/login.html')(request)

def custom_logout(request):
    """
    Custom logout view that handles both GET and POST requests
    """
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have been logged out successfully!')
        return render(request, 'users/thank_you.html')
    else:
        # For GET requests, show a simple confirmation page that auto-submits
        return render(request, 'users/logout.html')
