from django.views import View
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ConsultationRequest


class ConsultationCreateView(View):
    def post(self, request):
        name = request.POST.get("full_name")
        phone = request.POST.get("phone_number")
        car_type = request.POST.get("type_of_car")
        description = request.POST.get("description")

        ConsultationRequest.objects.create(
            full_name=name,
            phone_number=phone,
            type_of_car=car_type,
            description=description
        )
        messages.success(request, "درخواست شما با موفقیت ارسال شد. کارشناسان ما با شما تماس خواهند گرفت.")
        return redirect(request.META.get("HTTP_REFERER", "/"))
