from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import CustomerProfile, Address


# 🔹 Registration form (extends Django’s UserCreationForm)
class CustomerRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


# 🔹 Update basic user info
class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]


# 🔹 Update customer profile
class CustomerProfileForm(forms.ModelForm):
    class Meta:
        model = CustomerProfile
        fields = ["profile_image", "phone"]


# 🔹 Add or edit address
class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ["country", "city", "postal_code", "street"]
