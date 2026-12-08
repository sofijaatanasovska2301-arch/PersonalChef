from django.urls import path

from . import views

app_name = 'reservations'

urlpatterns = [
    path('reserve/<int:chef_id>/', views.create_reservation, name='create_reservation'),
    path('my-reservations/', views.my_reservations, name='my_reservations'),
    path('<int:reservation_id>/', views.reservation_detail, name='reservation_detail'),
    path('<int:reservation_id>/status/<str:new_status>/', views.update_reservation_status, name='update_status'),
    path('<int:reservation_id>/cancel/', views.cancel_reservation, name='cancel_reservation'),
]