from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from accounts.models import User
from reservations.models import Reservation
from .forms import ReviewForm
from .models import Review


@login_required
def add_review(request, chef_id, reservation_id=None):
    if not request.user.is_customer:
        messages.error(request, "Only customers can leave reviews.")
        return redirect('home')

    chef = get_object_or_404(User, id=chef_id, user_type='chef')
    reservation = None
    if reservation_id:
        reservation = get_object_or_404(Reservation, id=reservation_id, customer=request.user, chef=chef)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.chef = chef
            review.customer = request.user
            review.reservation = reservation
            review.save()
            messages.success(request, "Thanks for your review!")
            return redirect('chefs:chef_detail', chef_id=chef.id)
    else:
        form = ReviewForm()

    return render(request, 'reviews/review_form.html', {'form': form, 'chef': chef})


@login_required
def delete_review(request, review_id):
    review = get_object_or_404(Review, id=review_id, customer=request.user)
    chef_id = review.chef_id
    if request.method == 'POST':
        review.delete()
        messages.success(request, "Review deleted.")
    return redirect('chefs:chef_detail', chef_id=chef_id)