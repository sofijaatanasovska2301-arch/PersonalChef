from django import forms
from .models import Reservation
from personalchef.formutils import BootstrapFormMixin


class ReservationForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['event_date', 'event_type', 'number_of_people', 'allergies',
                  'nutritious_goals', 'special_requests']
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
            'allergies': forms.Textarea(attrs={'rows': 2, 'placeholder': 'e.g. peanuts, shellfish, dairy — or "none"'}),
            'nutritious_goals': forms.Textarea(attrs={'rows': 2, 'placeholder': 'e.g. low-carb, high-protein, keto, vegan'}),
            'special_requests': forms.Textarea(attrs={'rows': 2}),
            'number_of_people': forms.NumberInput(attrs={'min': 1}),
        }