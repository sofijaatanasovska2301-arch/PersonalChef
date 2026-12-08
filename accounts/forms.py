from django import forms
from django.contrib.auth.forms import UserCreationForm
from personalchef.formutils import BootstrapFormMixin
from .models import User, ChefProfile, CustomerProfile


class CustomerSignUpForm(BootstrapFormMixin, UserCreationForm):
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=20, required=False)
    location = forms.CharField(max_length=150, required=False)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'phone_number', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.user_type = User.UserType.CUSTOMER
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.phone_number = self.cleaned_data.get('phone_number', '')
        if commit:
            user.save()
            CustomerProfile.objects.create(user=user, location=self.cleaned_data.get('location', ''))
        return user


class ChefSignUpForm(BootstrapFormMixin, UserCreationForm):
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=20, required=False)
    location = forms.CharField(max_length=150, required=False)
    bio = forms.CharField(widget=forms.Textarea, required=False)
    years_of_experience = forms.IntegerField(min_value=0, required=False, initial=0)
    hourly_rate = forms.DecimalField(min_value=0, required=False, initial=0)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'phone_number', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.user_type = User.UserType.CHEF
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.phone_number = self.cleaned_data.get('phone_number', '')
        if commit:
            user.save()
            ChefProfile.objects.create(
                user=user,
                location=self.cleaned_data.get('location', ''),
                bio=self.cleaned_data.get('bio', ''),
                years_of_experience=self.cleaned_data.get('years_of_experience') or 0,
                hourly_rate=self.cleaned_data.get('hourly_rate') or 0,
            )
        return user


class ChefProfileForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = ChefProfile
        fields = ['bio', 'years_of_experience', 'location', 'hourly_rate', 'profile_photo']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }


class CustomerProfileForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = CustomerProfile
        fields = ['location', 'default_allergies']