from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from accounts.models import User
from .forms import ReservationForm
from .models import Reservation


@login_required
def create_reservation(request, chef_id):
    if not request.user.is_customer:
        messages.error(request, "Only customers can reserve a chef.")
        return redirect('home')

    chef = get_object_or_404(User, id=chef_id, user_type='chef')

    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.customer = request.user
            reservation.chef = chef
            reservation.save()
            messages.success(request, f"Your reservation request was sent to {chef}.")
            return redirect('reservations:my_reservations')
    else:
        form = ReservationForm()

    return render(request, 'reservations/reservation_form.html', {'form': form, 'chef': chef})


@login_required
def my_reservations(request):
    if request.user.is_customer:
        reservations = request.user.reservations_made.all()
        template = 'reservations/customer_reservations.html'
    else:
        reservations = request.user.reservations_received.all()
        template = 'reservations/chef_reservations.html'
    return render(request, template, {'reservations': reservations})


@login_required
def update_reservation_status(request, reservation_id, new_status):
    reservation = get_object_or_404(Reservation, id=reservation_id, chef=request.user)
    valid_statuses = dict(Reservation.Status.choices)
    if new_status in valid_statuses:
        reservation.status = new_status
        reservation.save()
        messages.success(request, f"Reservation marked as {valid_statuses[new_status]}.")
    return redirect('reservations:my_reservations')


@login_required
def cancel_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id, customer=request.user)
    if request.method == 'POST':
        reservation.status = Reservation.Status.CANCELLED
        reservation.save()
        messages.success(request, "Reservation cancelled.")
    return redirect('reservations:my_reservations')


@login_required
def reservation_detail(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id)
    if request.user not in (reservation.customer, reservation.chef):
        messages.error(request, "You don't have access to that reservation.")
        return redirect('home')
    return render(request, 'reservations/reservation_detail.html', {'reservation': reservation})