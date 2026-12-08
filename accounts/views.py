from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy

from .forms import CustomerSignUpForm, ChefSignUpForm, ChefProfileForm, CustomerProfileForm
from .models import User, ChefProfile, CustomerProfile


class PersonalChefLoginView(LoginView):
    template_name = 'accounts/login.html'


def choose_signup(request):
    return render(request, 'accounts/choose_signup.html')


def signup_customer(request):
    if request.method == 'POST':
        form = CustomerSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome to Personal Chef! Your customer account is ready.")
            return redirect('accounts:dashboard')
    else:
        form = CustomerSignUpForm()
    return render(request, 'accounts/signup.html', {'form': form, 'role': 'Customer'})


def signup_chef(request):
    if request.method == 'POST':
        form = ChefSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome to Personal Chef! Your chef profile is ready — add dishes and cuisines to get started.")
            return redirect('accounts:dashboard')
    else:
        form = ChefSignUpForm()
    return render(request, 'accounts/signup.html', {'form': form, 'role': 'Chef'})


@login_required
def dashboard(request):
    if request.user.is_chef:
        return redirect('chefs:chef_dashboard')
    return redirect('chefs:customer_dashboard')


@login_required
def edit_profile(request):
    user = request.user
    if user.is_chef:
        instance, _ = ChefProfile.objects.get_or_create(user=user)
        form_class = ChefProfileForm
    else:
        instance, _ = CustomerProfile.objects.get_or_create(user=user)
        form_class = CustomerProfileForm

    if request.method == 'POST':
        form = form_class(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect('accounts:dashboard')
    else:
        form = form_class(instance=instance)
    return render(request, 'accounts/edit_profile.html', {'form': form})


def public_chef_profile(request, chef_id):
    chef_user = get_object_or_404(User, id=chef_id, user_type=User.UserType.CHEF)
    return redirect('chefs:chef_detail', chef_id=chef_user.id)