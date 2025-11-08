from django.urls import path
from . import views

urlpatterns = [
    path('book/', views.create_booking, name='create_booking'),
    path('book/success/', views.booking_success, name='booking_success'),
]