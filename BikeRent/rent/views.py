from django.shortcuts import render, redirect
from .models import Booking
from .forms import BookingForm
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def create_booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
            return redirect("booking_success")
    else:
        form = BookingForm()
    return render(request, "rent/booking_form.html", {"form": form})


def booking_success(request):
    return render(request, "rent/booking_success.html")

# Create your views here.
