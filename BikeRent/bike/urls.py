from django.urls import path
from .views import BikeListView, BikeDetailView, StationView

urlpatterns = [
    path("bikes/", BikeListView.as_view()),
    path("bikes/<int:bike_id>/", BikeDetailView.as_view()),
]
