import json
from django.http import JsonResponse, HttpRequest, HttpResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator

from .models import Bike, Station

def serialize_bike(bike: Bike) -> dict:
    """Преобразование объекта Bike в словарь"""
    return {
        "id": bike.id,
        "name": bike.name,
        "brand": bike.brand,
        "category": bike.category,
        "colour": bike.colour,
        "electricity": bike.electricity,
        "available": bike.available,
        "comments": bike.comments,
        "station": bike.station.name if bike.station else None,
        "station_id": bike.station.id if bike.station else None,
    }

@method_decorator(csrf_exempt, name="dispatch")
class BikeListView(View):
    """Список всех велосипедов и создание нового"""

    def get(self, request: HttpRequest):
        # Получаем параметры страницы из запроса
        try:
            page = int(request.GET.get("page", 1))
            per_page = int(request.GET.get("per_page", 10))
        except ValueError:
            return JsonResponse({"error": "Параметры 'page' и 'per_page' должны быть числами"}, status=400)
        # Получаем все велосипеды
        bikes = Bike.objects.all().order_by("id")

        # Пагинация
        paginator = Paginator(bikes, per_page)
        page_obj = paginator.get_page(page)

        response_data = {
            "count": paginator.count,
            "num_pages": paginator.num_pages,
            "current_page": page_obj.number,
            "results": [serialize_bike(bike) for bike in page_obj],
        }
        return JsonResponse(response_data, safe=False)

    def post(self, request: HttpRequest):
        # Создание нового велосипеда
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Некорректный JSON"}, status=400)

        try:
            station = get_object_or_404(Station, id=data.get("station_id"))

            bike = Bike.objects.create(
                name=data.get("name"),
                brand=data.get("brand"),
                category=data.get("category"),
                colour=data.get("colour"),
                electricity=data.get("electricity", False),
                available=data.get("available", True),
                comments=data.get("comments", ""),
                station=station,
            )

            return JsonResponse({"id": bike.id, "message": "Велосипед успешно добавлен"}, status=201)

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)


@method_decorator(csrf_exempt, name="dispatch")
class BikeDetailView(View):
    """Детальный просмотр, изменение и удаление велосипеда"""

    def get(self, request: HttpRequest, bike_id: int):
        bike = get_object_or_404(Bike, id=bike_id)
        return JsonResponse(serialize_bike(bike))

    def patch(self, request: HttpRequest, bike_id: int):
        bike = get_object_or_404(Bike, id=bike_id)

        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Некорректный JSON"}, status=400)

        # Обновление стандартных полей
        for field in ["name", "brand", "category", "colour", "electricity", "available", "comments"]:
            if field in data:
                setattr(bike, field, data[field])

        if "station_id" in data:
            station = get_object_or_404(Station, id=data["station_id"])
            bike.station = station

        bike.save()
        return JsonResponse({"message": "Данные велосипеда обновлены"})

    def delete(self, request: HttpRequest, bike_id: int):
        bike = get_object_or_404(Bike, id=bike_id)
        bike.delete()
        return HttpResponse(status=204)

@method_decorator(csrf_exempt, name="dispatch")
class StationView(View):
    """Список и создание станций"""

    def get(self, request: HttpRequest):
        stations = list(Station.objects.values("id", "name", "location", "capacity"))
        return JsonResponse(stations, safe=False)

    def post(self, request: HttpRequest):
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Некорректный JSON"}, status=400)

        try:
            station = Station.objects.create(
                name=data["name"],
                location=data["location"],
                capacity=data.get("capacity", 0),
            )
            return JsonResponse(
                {"id": station.id, "message": "Станция успешно создана"}, status=201
            )
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

@method_decorator(csrf_exempt, name="dispatch")
class StationDetailView(View):
    """Просмотр, изменение и удаление станции"""

    def get(self, request: HttpRequest, station_id: int):
        station = get_object_or_404(Station, id=station_id)
        return JsonResponse({
            "id": station.id,
            "name": station.name,
            "location": station.location,
            "capacity": station.capacity,
        })

    def patch(self, request: HttpRequest, station_id: int):
        station = get_object_or_404(Station, id=station_id)
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Некорректный JSON"}, status=400)

        for field in ["name", "location", "capacity"]:
            if field in data:
                setattr(station, field, data[field])

        station.save()
        return JsonResponse({"message": "Станция обновлена"})

    def delete(self, request: HttpRequest, station_id: int):
        station = get_object_or_404(Station, id=station_id)
        station.delete()
        return HttpResponse(status=204)

# Create your views here.
