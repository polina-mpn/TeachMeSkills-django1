from django.conf import settings
from django.db import models

# Create your models here.
class Bike(models.Model):
    class Category(models.TextChoices):
        ROAD = "road", "Шоссейный"
        MTV = "mtv", "Горный"
        CITY = "city", "Городской"
        ELECTRIC = "electric", "Электровелосипед"

    class Color(models.TextChoices):
        BLACK = "black", "Черный"
        BLUE = "blue", "Синий"
        GREEN = "green", "Зеленый"
        YELLOW = "yellow", "Желтый"
        RED = "red", "Красный"

    class Brand(models.TextChoices):
        TREK = "trek", "Trek"
        KELLYS = "kellys", "Kellys"
        GIANT = "giant", "Giant"
        SCOTT = "scott", "Scott"
        CUBE = "cube", "Cube"

    category = models.CharField(max_length=20, choices=Category.choices, blank=True, null=True, verbose_name="Category",)
    name = models.CharField(max_length=1024, blank=True)
    brand = models.CharField(max_length=50, choices=Brand.choices, verbose_name="Bike Brand")
    electricity = models.BooleanField(default=False)
    color = models.CharField(max_length=20, choices=Color.choices, verbose_name="Color")
    available = models.BooleanField(default=True)

    station = models.ForeignKey(
        "Station", on_delete=models.PROTECT, related_name="bikes"
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="bikes",
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Bike name {self.name or 'No name'}"

class Station(models.Model):
    name = models.CharField(max_length=1024, unique=True)
    location = models.CharField(max_length=1024)
    capacity = models.IntegerField(default=0)

    def __str__(self):
        return f"Station {self.name} ({self.location})"

    @property
    def is_big_capacity(self):
        return self.capacity > 100
# Create your models here.
