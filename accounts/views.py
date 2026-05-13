from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm

from .forms import UserRegisterForm, ProfileUpdateForm


def register(request):
    # Prevent staff/admin accounts from using student registration page
    if request.user.is_authenticated and request.user.is_staff:
        messages.error(request, 'Admin accounts must use the admin login page.')
        return redirect('admin_login')

    if request.method == 'POST':

        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
    else:
        form = UserRegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def user_login(request):
    # Intern login page should reject staff/admin accounts.
    # However, still make redirects role-safe in case a staff user reaches this endpoint.
    next_url = request.POST.get('next') or request.GET.get('next')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_staff:
                messages.info(request, 'Admin users must use the admin login page.')
                return redirect('dashboard')
            return redirect(next_url or 'home')

    else:
        # If already authenticated and staff, prevent landing on intern flow
        if request.user.is_authenticated and request.user.is_staff:
            messages.error(request, 'Admin accounts must login using the admin login page.')
            return redirect('admin_login')
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form, 'next': next_url})



def user_logout(request):
    logout(request)
    return redirect('home')


@login_required
def profile(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=request.user.profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=request.user.profile)

    return render(request, 'accounts/profile.html', {'form': form})


def admin_login(request):
    """Custom admin login page.

    This is separate from Django's built-in /admin/.
    Allows only staff users to proceed.
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('dashboard')
            messages.error(request, 'You are not allowed to access admin dashboard')
            logout(request)
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'accounts/admin_login.html')
