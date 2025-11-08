from django.urls import path
from .views import BikeListView, BikeDetailView, StationView

urlpatterns = [
    path("", BikeListView.as_view(), name='bike-list'),
    path("<int:bike_id>/", BikeDetailView.as_view(), name='bike-detail'),
]
