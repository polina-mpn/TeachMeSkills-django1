from django.contrib import admin
from .models import Bike, Station
# # Register your models here.
@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ('brand', 'category', 'name', 'available', 'electricity')
    list_filter = (
        "available",
        "electricity",
        "station",
        "brand",
        "name",
    )
    list_editable = ("available", "electricity")
    search_fields = ("name", "brand", "station__name")
    ordering = ("-name",)

class BikeInline(admin.StackedInline):
    model = Bike
    extra = 1
    fields = (
        "name",
        "brand",
        "category",
    )
    readonly_fields = (
        "name",
        "brand",
        "category",
    )

@admin.register(Station)
class StationAdmin(admin.ModelAdmin):
    inlines = [BikeInline]
    list_display = (
        "name",
        "is_big_capacity",
    )

    def is_big_capacity(self, obj):
        return obj.is_big_capacity

    is_big_capacity.boolean = True
    is_big_capacity.short_description = "Is big capacity?"