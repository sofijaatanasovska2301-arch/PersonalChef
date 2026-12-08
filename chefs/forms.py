from django import forms
from .models import Dish, Cuisine, Availability
from personalchef.formutils import BootstrapFormMixin

class DishForm(BootstrapFormMixin, forms.ModelForm):
    cuisines = forms.ModelMultipleChoiceField(
        queryset=Cuisine.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )
    new_cuisine = forms.CharField(
        required=False,
        help_text="Don't see your cuisine listed? Type a new one here.",
        widget=forms.TextInput(attrs={'placeholder': 'e.g. Ethiopian'})
    )

    class Meta:
        model = Dish
        fields = ['name', 'description', 'cuisines', 'price', 'photo',
                  'is_vegetarian', 'is_vegan', 'is_gluten_free']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def save(self, commit=True):
        dish = super().save(commit=commit)
        new_cuisine_name = self.cleaned_data.get('new_cuisine')
        if new_cuisine_name:
            cuisine, _ = Cuisine.objects.get_or_create(name=new_cuisine_name.strip().title())
            dish.cuisines.add(cuisine)
        return dish


class AvailabilityForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Availability
        fields = ['date', 'is_available', 'note']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'note': forms.TextInput(attrs={'placeholder': 'Optional note'}),
        }


class ChefSearchForm(BootstrapFormMixin, forms.Form):
    q = forms.CharField(required=False, label='Search dish or chef name')
    cuisine = forms.ModelChoiceField(queryset=Cuisine.objects.all(), required=False)

