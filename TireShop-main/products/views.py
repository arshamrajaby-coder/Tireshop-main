from django.views.generic import ListView
from .models import Tire
from django.views.generic import ListView, View
from django.shortcuts import redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Tire, Favorite
from django.shortcuts import render
from django.views.generic import TemplateView


class ProductTempView(TemplateView):
    template_name = "products.html"

class FavoriteTempView(TemplateView):
    template_name = "favorite.html"

class IndexView(ListView):
    model = Tire
    template_name = 'index.html'
    context_object_name = 'tires'

    def get_queryset(self):
        return Tire.objects.filter(discount__isnull=False)

class TireListView(ListView):
    model = Tire
    template_name = 'products.html'
    context_object_name = 'tires'
    paginate_by = 10

    def get_queryset(self):
        queryset = Tire.objects.all()

        car_model = self.request.GET.get('car_model')
        product_type = self.request.GET.get('product_type')
        brand = self.request.GET.get('brand')
        size = self.request.GET.get('size')

        if car_model:
            queryset = queryset.filter(group__group_name__iexact=car_model)
        if product_type:
            queryset = queryset.filter(product_type__iexact=product_type)
        if brand:
            queryset = queryset.filter(brand__name__iexact=brand)
        if size:
            queryset = queryset.filter(size__size_name__iexact=size)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['car_models'] = Tire.objects.values_list('group__group_name', flat=True).distinct()
        context['product_types'] = Tire.objects.values_list('product_type', flat=True).distinct()
        context['brands'] = Tire.objects.values_list('brand__name', flat=True).distinct()
        context['size'] = Tire.objects.values_list('size__size_name', flat=True).distinct()

        context['selected_car_model'] = self.request.GET.get('car_model', '')
        context['selected_product_type'] = self.request.GET.get('product_type', '')
        context['selected_brand'] = self.request.GET.get('brand', '')
        context['selected_size'] = self.request.GET.get('size', '')

        return context


class FavoriteListView(LoginRequiredMixin, ListView):
    model = Favorite
    template_name = 'favorite.html'
    context_object_name = 'favorites'

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)

class AddToFavoriteView(LoginRequiredMixin, View):
    def post(self, request, tire_id):
        tire = Tire.objects.get(id=tire_id)
        Favorite.objects.get_or_create(user=request.user, tire=tire)
        return redirect('favorites')

class RemoveFromFavoriteView(LoginRequiredMixin, View):
    def post(self, request, tire_id):
        Favorite.objects.filter(user=request.user, tire_id=tire_id).delete()
        return redirect('favorites')