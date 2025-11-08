from django.test import TestCase
from django.urls import reverse
from .models import Booking
from .forms import BookingForm
from bike.models import Bike, Station
from django.utils import timezone
from django.contrib.auth import get_user_model

User = get_user_model()

class BookingViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="password")
        self.client.login(username="testuser", password="password")
        self.station = Station.objects.create(name="Test Station", location="Somewhere")
        self.bike = Bike.objects.create(name="Test Bike", available=True, station=self.station)
        self.valid_data = {
            "name": "Тестовый пользователь",
            "email": "test@example.com",
            "bike": self.bike.id,
            "start_time": timezone.now().isoformat(timespec='minutes'),
            "end_time": (timezone.now() + timezone.timedelta(hours=1)).isoformat(timespec='minutes'),
        }
        self.invalid_data = {
            "name": "",
            "email": "not-an-email",
        }

    def test_booking_form_template_renders(self):
        """Страница с формой бронирования открывается и использует правильный шаблон"""
        url = reverse("create_booking")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "rent/booking_form.html")
        self.assertIsInstance(response.context["form"], BookingForm)

    def test_booking_creation_success(self):
        """Проверяем, что при корректных данных создаётся новая бронь"""
        url = reverse("create_booking")
        response = self.client.post(url, data=self.valid_data, follow=True)

        # После успешного бронирования должно быть перенаправление
        self.assertRedirects(response, reverse("booking_success"))

        # Проверяем, что бронь появилась в базе
        self.assertEqual(Booking.objects.count(), 1)
        booking = Booking.objects.first()
        self.assertEqual(booking.user, self.user)
        self.assertEqual(booking.bike, self.bike)

    def test_booking_creation_invalid_data(self):
        """При неверных данных форма не сохраняется"""
        url = reverse("create_booking")
        response = self.client.post(url, data=self.invalid_data)

        # Остаёмся на той же странице
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "rent/booking_form.html")

        # Бронь не создаётся
        self.assertEqual(Booking.objects.count(), 0)
        self.assertContains(response, "This field is required.")  # Сообщение об ошибке

    def test_booking_success_page_renders(self):
        """Страница успеха отображается корректно"""
        url = reverse("booking_success")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "rent/booking_success.html")


# Create your tests here.
