from django.db import models
from django.contrib.auth.models import User
from bike.models import Bike

class Booking(models.Model):
    bike = models.ForeignKey(Bike, on_delete=models.CASCADE, related_name='bookings')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Бронирование {self.bike} от {self.start_time} до {self.end_time} пользователем {self.user}"


# Create your models here.
