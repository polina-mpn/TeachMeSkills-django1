from django.shortcuts import render, redirect
from .models import Booking
from .forms import BookingForm


def create_booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
        return redirect("booking_success")  # редирект после успешного сохранения
    else:
        form = BookingForm()

    context = {"form": form}
    return render(request, "rent/booking_form.html", context)


def booking_success(request):
    return render(request, "rent/booking_success.html")
#
# # Create your views here.
