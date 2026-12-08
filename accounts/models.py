from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class UserType(models.TextChoices):
        CUSTOMER = 'customer', 'Customer'
        CHEF = 'chef', 'Chef'

    user_type = models.CharField(max_length=10, choices=UserType.choices, default=UserType.CUSTOMER)
    phone_number = models.CharField(max_length=20, blank=True)

    @property
    def is_chef(self):
        return self.user_type == self.UserType.CHEF

    @property
    def is_customer(self):
        return self.user_type == self.UserType.CUSTOMER

    def __str__(self):
        return self.get_full_name() or self.username


class ChefProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='chef_profile')
    bio = models.TextField(blank=True)
    years_of_experience = models.PositiveIntegerField(default=0)
    location = models.CharField(max_length=150, blank=True)
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    profile_photo = models.ImageField(upload_to='chef_photos/', blank=True, null=True)

    def average_rating(self):
        reviews = self.user.reviews_received.all()
        if not reviews:
            return None
        return round(sum(r.rating for r in reviews) / reviews.count(), 1)

    def review_count(self):
        return self.user.reviews_received.count()

    def __str__(self):
        return f"Chef {self.user.get_full_name() or self.user.username}"


class CustomerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='customer_profile')
    location = models.CharField(max_length=150, blank=True)
    default_allergies = models.CharField(max_length=255, blank=True, help_text="Common allergies, comma separated")

    def __str__(self):
        return f"Customer {self.user.get_full_name() or self.user.username}"
