from django.db import models


class ConsultationRequest(models.Model):
    full_name = models.CharField("نام و نام خانوادگی", max_length=200)
    phone_number = models.CharField("شماره تماس", max_length=20)
    type_of_car = models.CharField("مدل ماشین", max_length=50, blank=True)
    description = models.TextField("توضیحات", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "درخواست مشاوره"
        verbose_name_plural = "درخواست‌های مشاوره"

    def __str__(self):
        return f"{self.full_name} - {self.phone_number}"
