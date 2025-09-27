from django.shortcuts import render
from django.views.generic import TemplateView


class IndexView(TemplateView):
    template_name = "index.html"

class BrandView(TemplateView):
    template_name = "brand.html"

class WeblogView(TemplateView):
    template_name = "weblog.html"
