from django.contrib import admin

from .models import Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('customer', 'chef', 'event_date', 'event_type', 'number_of_people', 'status')
    list_filter = ('status', 'event_type')
    search_fields = ('customer__username', 'chef__username')