from django.conf import settings
from django.db import models
from django.urls import reverse


class Cuisine(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Dish(models.Model):
    chef = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='dishes',
                              limit_choices_to={'user_type': 'chef'})
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    cuisines = models.ManyToManyField(Cuisine, related_name='dishes', blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    photo = models.ImageField(upload_to='dish_photos/', blank=True, null=True)
    is_vegetarian = models.BooleanField(default=False)
    is_vegan = models.BooleanField(default=False)
    is_gluten_free = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.chef})"

    def get_absolute_url(self):
        return reverse('chefs:dish_detail', args=[self.id])


class Availability(models.Model):
    chef = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                             related_name='availability_dates',
                              limit_choices_to={'user_type': 'chef'})
    date = models.DateField()
    is_available = models.BooleanField(default=True)
    note = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['date']
        unique_together = ('chef', 'date')
        verbose_name_plural = 'Availabilities'

    def __str__(self):
        status = 'Available' if self.is_available else 'Unavailable'
        return f"{self.chef} - {self.date} ({status})"
