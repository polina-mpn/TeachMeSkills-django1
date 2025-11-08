from django.test import TestCase, Client
from django.urls import reverse
from bike.models import Bike, Station
from django.contrib.auth import get_user_model
import json

User = get_user_model()


class BikeModelTests(TestCase):
    def setUp(self):
        # Создаем тестового пользователя
        self.user = User.objects.create_user(username="testuser", password="password")
        # Создаем тестовую станцию
        self.station = Station.objects.create(name="Test Station", location="Somewhere", capacity=50)
        # Создаем тестовый велосипед
        self.bike = Bike.objects.create(
            name="Test Bike",
            brand=Bike.Brand.TREK,
            category=Bike.Category.ROAD,
            electricity=False,
            color=Bike.Color.RED,
            available=True,
            station=self.station,
            owner=self.user
        )
        self.client = Client()

    def test_bike_str(self):
        """Проверка __str__ метода"""
        self.assertEqual(str(self.bike), "Bike name Test Bike")

    def test_bike_creation(self):
        """Проверка создания велосипеда"""
        self.assertEqual(Bike.objects.count(), 1)
        bike = Bike.objects.first()
        self.assertEqual(bike.name, "Test Bike")
        self.assertEqual(bike.station, self.station)
        self.assertEqual(bike.owner, self.user)

    def test_station_capacity_property(self):
        """Проверка свойства is_big_capacity у станции"""
        self.assertFalse(self.station.is_big_capacity)
        self.station.capacity = 150
        self.assertTrue(self.station.is_big_capacity)


class BikeAPITests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="testuser", password="password")

# Create your tests here.
