from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, ChefProfile, CustomerProfile


@admin.register(User)
class PersonalChefUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Personal Chef Info', {'fields': ('user_type', 'phone_number')}),
    )
    list_display = ('username', 'email', 'user_type', 'is_staff')
    list_filter = ('user_type', 'is_staff')


admin.site.register(ChefProfile)
admin.site.register(CustomerProfile)