from django.urls import path

from . import views

app_name = 'reviews'

urlpatterns = [
    path('add/<int:chef_id>/', views.add_review, name='add_review'),
    path('add/<int:chef_id>/<int:reservation_id>/', views.add_review, name='add_review_for_reservation'),
    path('delete/<int:review_id>/', views.delete_review, name='delete_review'),
]