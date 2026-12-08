from django.contrib import admin

from .models import Cuisine, Dish, Availability


@admin.register(Cuisine)
class CuisineAdmin(admin.ModelAdmin):
    search_fields = ['name']


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'chef', 'price', 'created_at')
    list_filter = ('cuisines', 'is_vegetarian', 'is_vegan', 'is_gluten_free')
    search_fields = ('name', 'chef__username')


@admin.register(Availability)
class AvailabilityAdmin(admin.ModelAdmin):
    list_display = ('chef', 'date', 'is_available')
    list_filter = ('is_available',)