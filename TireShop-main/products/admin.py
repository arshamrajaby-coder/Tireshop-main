from django.contrib import admin
from .models import Size, Brand, Group, Country, Car, Tire
from django.utils.html import format_html


@admin.register(Size)
class SizeAdmin(admin.ModelAdmin):
    search_fields = ('size_name',)


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    search_fields = ('group_name',)


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    search_fields = ('country_name',)


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Tire)
class TireAdmin(admin.ModelAdmin):
    list_display = ('brand', 'size', 'group', 'region', 'price', 'discount', 'quantity', 'image_tag')
    list_filter = ('brand', 'size', 'group', 'region', 'car')
    search_fields = ('brand__name', 'size__size_name', 'group__group_name', 'region__country_name', 'car__name')
    autocomplete_fields = ('brand', 'size', 'group', 'region', 'car')
    fields = ('brand', 'size', 'group', 'region', 'car', 'price', 'discount', 'quantity', 'image')

    save_as = True

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return "-"
    image_tag.short_description = "تصویر"