import calendar
from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q, Avg, Count
from django.shortcuts import render, redirect, get_object_or_404

from accounts.models import User
from reviews.models import Review
from .forms import DishForm, AvailabilityForm, ChefSearchForm
from .models import Dish, Cuisine, Availability


def chef_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_chef:
            messages.error(request, "Only chefs can access that page.")
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper

def customer_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_customer:
            messages.error(request, "Only customers can access that page.")
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper


@chef_required
def chef_dashboard(request):
    dishes = request.user.dishes.all()
    upcoming = request.user.availability_dates.filter(date__gte=date.today(), is_available=True)[:10]
    reservations = request.user.reservations_received.all().order_by('-created_at')[:10]
    unread_count = request.user.received_messages.filter(is_read=False).count()
    return render(request, 'chefs/chef_dashboard.html', {
        'dishes': dishes,
        'upcoming': upcoming,
        'reservations': reservations,
        'unread_count': unread_count,
    })


@customer_required
def customer_dashboard(request):
    reservations = request.user.reservations_made.all().order_by('-created_at')[:10]
    unread_count = request.user.received_messages.filter(is_read=False).count()
    featured_chefs = User.objects.filter(user_type='chef').annotate(
        avg_rating=Avg('reviews_received__rating')
    ).order_by('-avg_rating')[:6]
    return render(request, 'chefs/customer_dashboard.html', {
        'reservations': reservations,
        'unread_count': unread_count,
        'featured_chefs': featured_chefs,
    })


@chef_required
def dish_list_manage(request):
    dishes = request.user.dishes.all()
    return render(request, 'chefs/dish_list_manage.html', {'dishes': dishes})


@chef_required
def dish_create(request):
    if request.method == 'POST':
        form = DishForm(request.POST, request.FILES)
        if form.is_valid():
            dish = form.save(commit=False)
            dish.chef = request.user
            dish.save()
            form.save_m2m()
            form.save()
            messages.success(request, f'"{dish.name}" was added to your menu.')
            return redirect('chefs:dish_list_manage')
    else:
        form = DishForm()
    return render(request, 'chefs/dish_form.html', {'form': form, 'title': 'Add a Dish'})


@chef_required
def dish_edit(request, dish_id):
    dish = get_object_or_404(Dish, id=dish_id, chef=request.user)
    if request.method == 'POST':
        form = DishForm(request.POST, request.FILES, instance=dish)
        if form.is_valid():
            form.save()
            messages.success(request, f'"{dish.name}" was updated.')
            return redirect('chefs:dish_list_manage')
    else:
        form = DishForm(instance=dish)
    return render(request, 'chefs/dish_form.html', {'form': form, 'title': 'Edit Dish'})


@chef_required
def dish_delete(request, dish_id):
    dish = get_object_or_404(Dish, id=dish_id, chef=request.user)
    if request.method == 'POST':
        dish.delete()
        messages.success(request, 'Dish removed from your menu.')
        return redirect('chefs:dish_list_manage')
    return render(request, 'chefs/dish_confirm_delete.html', {'dish': dish})


def dish_detail(request, dish_id):
    dish = get_object_or_404(Dish, id=dish_id)
    return render(request, 'chefs/dish_detail.html', {'dish': dish})



@chef_required
def availability_calendar(request):
    year = int(request.GET.get('year', date.today().year))
    month = int(request.GET.get('month', date.today().month))

    cal = calendar.Calendar(firstweekday=6)
    avail_qs = Availability.objects.filter(chef=request.user, date__year=year, date__month=month)
    avail_map = {a.date: a for a in avail_qs}

    weeks = []
    for week_dates in cal.monthdatescalendar(year, month):
        week = []
        for d in week_dates:
            if d.month != month:
                week.append(None)
            else:
                week.append({'date': d, 'avail': avail_map.get(d)})
        weeks.append(week)

    prev_month = month - 1 or 12
    prev_year = year - 1 if month == 1 else year
    next_month = month + 1 if month < 12 else 1
    next_year = year + 1 if month == 12 else year

    if request.method == 'POST':
        form = AvailabilityForm(request.POST)
        if form.is_valid():
            av, created = Availability.objects.update_or_create(
                chef=request.user,
                date=form.cleaned_data['date'],
                defaults={
                    'is_available': form.cleaned_data['is_available'],
                    'note': form.cleaned_data['note'],
                }
            )
            messages.success(request, f"Availability for {av.date} saved.")
            return redirect(f"{request.path}?year={year}&month={month}")
    else:
        form = AvailabilityForm()

    return render(request, 'chefs/availability_calendar.html', {
        'weeks': weeks,
        'avail_map': avail_map,
        'month_name': calendar.month_name[month],
        'year': year,
        'month': month,
        'prev_month': prev_month,
        'prev_year': prev_year,
        'next_month': next_month,
        'next_year': next_year,
        'form': form,
        'today': date.today(),
    })


@chef_required
def availability_delete(request, avail_id):
    av = get_object_or_404(Availability, id=avail_id, chef=request.user)
    year, month = av.date.year, av.date.month
    av.delete()
    messages.success(request, "Availability entry removed.")
    return redirect(f"/chefs/calendar/?year={year}&month={month}")



def chef_list(request):
    form = ChefSearchForm(request.GET or None)
    chefs = User.objects.filter(user_type='chef').annotate(avg_rating=Avg('reviews_received__rating'))

    q = request.GET.get('q', '').strip()
    cuisine_id = request.GET.get('cuisine')

    if q:
        chefs = chefs.filter(
            Q(first_name__icontains=q) | Q(last_name__icontains=q) |
            Q(username__icontains=q) | Q(dishes__name__icontains=q)
        ).distinct()
    if cuisine_id:
        chefs = chefs.filter(dishes__cuisines__id=cuisine_id).distinct()

    paginator = Paginator(chefs, 9)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'chefs/chef_list.html', {
        'form': form,
        'page_obj': page_obj,
        'cuisines': Cuisine.objects.all(),
    })


def chef_detail(request, chef_id):
    chef = get_object_or_404(User, id=chef_id, user_type='chef')
    dishes = chef.dishes.all()
    reviews = chef.reviews_received.select_related('customer').order_by('-created_at')
    avg_rating = reviews.aggregate(avg=Avg('rating'))['avg']
    upcoming = chef.availability_dates.filter(date__gte=date.today(), is_available=True).order_by('date')[:15]
    return render(request, 'chefs/chef_detail.html', {
        'chef': chef,
        'dishes': dishes,
        'reviews': reviews,
        'avg_rating': avg_rating,
        'upcoming': upcoming,
    })


def dish_search(request):
    q = request.GET.get('q', '').strip()
    cuisine_id = request.GET.get('cuisine')
    dishes = Dish.objects.select_related('chef').all()
    if q:
        dishes = dishes.filter(Q(name__icontains=q) | Q(description__icontains=q))
    if cuisine_id:
        dishes = dishes.filter(cuisines__id=cuisine_id)
    dishes = dishes.distinct()

    paginator = Paginator(dishes, 9)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'chefs/dish_search.html', {
        'page_obj': page_obj,
        'cuisines': Cuisine.objects.all(),
        'q': q,
        'selected_cuisine': cuisine_id,
    })