from django.contrib import admin
from .models import Place, PlacePhoto


class PlacePhotoInline(admin.TabularInline):
    model = PlacePhoto
    extra = 1


@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ('name', 'province', 'region', 'category')
    search_fields = ('name', 'province', 'region', 'category')
    list_filter = ('category', 'region')
    inlines = [PlacePhotoInline]


@admin.register(PlacePhoto)
class PlacePhotoAdmin(admin.ModelAdmin):
    list_display = ('place', 'caption')
    search_fields = ('place__name', 'caption')