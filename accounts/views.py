from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import CustomerRegistrationForm, CustomerProfileForm, UserForm, AddressForm
from .models import CustomerProfile, Address


# 🔹 User Registration (Sign Up)
def signup_view(request):
    if request.method == "POST":
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create linked CustomerProfile automatically
            CustomerProfile.objects.create(user=user)
            login(request, user)  # auto-login after registration
            return redirect("home")
    else:
        form = CustomerRegistrationForm()
    return render(request, "accounts/signup.html", {"form": form})


# 🔹 User Login
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = AuthenticationForm()
    return render(request, "accounts/login.html", {"form": form})


# 🔹 User Logout
@login_required
def logout_view(request):
    logout(request)
    return redirect("login")


# 🔹 Profile Display
@login_required
def profile_view(request):
    profile = get_object_or_404(CustomerProfile, user=request.user)
    return render(request, "accounts/profile.html", {"profile": profile})


# 🔹 Profile Edit (User + Profile + Address)
@login_required
def profile_edit(request):
    profile = get_object_or_404(CustomerProfile, user=request.user)

    if request.method == "POST":
        user_form = UserForm(request.POST, instance=request.user)
        profile_form = CustomerProfileForm(request.POST, request.FILES, instance=profile)
        address_form = AddressForm(request.POST)

        if user_form.is_valid() and profile_form.is_valid() and address_form.is_valid():
            user_form.save()
            profile_form.save()
            address = address_form.save()
            profile.address.add(address)  # link new address to profile
            return redirect("profile")
    else:
        user_form = UserForm(instance=request.user)
        profile_form = CustomerProfileForm(instance=profile)
        address_form = AddressForm()

    return render(request, "accounts/profile_edit.html", {
        "user_form": user_form,
        "profile_form": profile_form,
        "address_form": address_form,
    })
