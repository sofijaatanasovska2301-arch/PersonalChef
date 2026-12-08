from django.contrib.auth.views import LogoutView
from django.urls import path

from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.PersonalChefLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('signup/', views.choose_signup, name='choose_signup'),
    path('signup/customer/', views.signup_customer, name='signup_customer'),
    path('signup/chef/', views.signup_chef, name='signup_chef'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('chef/<int:chef_id>/', views.public_chef_profile, name='public_chef_profile'),
]

