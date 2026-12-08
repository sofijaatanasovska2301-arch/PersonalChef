from django.conf import settings
from django.db import models


class Reservation(models.Model):
    class EventType(models.TextChoices):
        BIRTHDAY = 'birthday', 'Birthday'
        ANNIVERSARY = 'anniversary', 'Anniversary'
        DINNER_PARTY = 'dinner_party', 'Dinner Party'
        CORPORATE = 'corporate', 'Corporate Event'
        WEDDING = 'wedding', 'Wedding'
        HOLIDAY = 'holiday', 'Holiday Gathering'
        WEEKLY_MEAL_PREP = 'meal_prep', 'Weekly Meal Prep'
        OTHER = 'other', 'Other'

    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        CONFIRMED = 'confirmed', 'Confirmed'
        DECLINED = 'declined', 'Declined'
        COMPLETED = 'completed', 'Completed'
        CANCELLED = 'cancelled', 'Cancelled'

    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                  related_name='reservations_made', limit_choices_to={'user_type': 'customer'})
    chef = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                              related_name='reservations_received', limit_choices_to={'user_type': 'chef'})
    event_date = models.DateField()
    event_type = models.CharField(max_length=20, choices=EventType.choices, default=EventType.OTHER)
    number_of_people = models.PositiveIntegerField(default=1)
    allergies = models.TextField(blank=True, help_text="List any allergies or food intolerances")
    nutritious_goals = models.TextField(blank=True, help_text="e.g. low-carb, high-protein, keto, vegan, etc.")
    special_requests = models.TextField(blank=True)
    status = models.CharField(max_length=15, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Reservation: {self.customer} with {self.chef} on {self.event_date}"