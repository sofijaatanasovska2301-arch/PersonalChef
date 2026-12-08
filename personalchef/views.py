from django.db.models import Avg
from django.shortcuts import render

from accounts.models import User
from chefs.models import Cuisine, Dish


def home(request):
    featured_chefs = User.objects.filter(user_type='chef').annotate(
        avg_rating=Avg('reviews_received__rating')
    ).order_by('-avg_rating')[:6]
    cuisines = Cuisine.objects.all()[:12]
    featured_dishes = Dish.objects.select_related('chef').order_by('-created_at')[:6]
    return render(request, 'home.html', {
        'featured_chefs': featured_chefs,
        'cuisines': cuisines,
        'featured_dishes': featured_dishes,
    })