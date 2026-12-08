from django.urls import path

from . import views

app_name = 'chefs'

urlpatterns = [
    path('dashboard/chef/', views.chef_dashboard, name='chef_dashboard'),
    path('dashboard/customer/', views.customer_dashboard, name='customer_dashboard'),

    path('menu/', views.dish_list_manage, name='dish_list_manage'),
    path('menu/add/', views.dish_create, name='dish_create'),
    path('menu/<int:dish_id>/edit/', views.dish_edit, name='dish_edit'),
    path('menu/<int:dish_id>/delete/', views.dish_delete, name='dish_delete'),
    path('dish/<int:dish_id>/', views.dish_detail, name='dish_detail'),

    path('calendar/', views.availability_calendar, name='availability_calendar'),
    path('calendar/<int:avail_id>/delete/', views.availability_delete, name='availability_delete'),

    path('search/chefs/', views.chef_list, name='chef_list'),
    path('search/dishes/', views.dish_search, name='dish_search'),
    path('chef/<int:chef_id>/', views.chef_detail, name='chef_detail'),
]