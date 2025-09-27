from django.db import models
from django.conf import settings


class Size(models.Model):
    size_name = models.CharField(max_length=150, unique=True, db_index=True)

    def __str__(self):
        return self.size_name

    class Meta:
        verbose_name = "سایز"
        verbose_name_plural = "سایز ها"


class Brand(models.Model):
    name = models.CharField(max_length=250, unique=True, db_index=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "برند"
        verbose_name_plural = "برند ها"


class Group(models.Model):
    group_name = models.CharField(max_length=200, unique=True, db_index=True)

    def __str__(self):
        return self.group_name

    class Meta:
        verbose_name = "گل"
        verbose_name_plural = "گل ها"


class Country(models.Model):
    country_name = models.CharField(max_length=255, unique=True, db_index=True)

    def __str__(self):
        return self.country_name

    class Meta:
        verbose_name = "کشور"
        verbose_name_plural = "کشور ها"

class Car(models.Model):
    name = models.CharField(max_length=250, unique=True, db_index=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "ماشین"
        verbose_name_plural = "ماشین ها"

class Tire(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="tires")
    size = models.ForeignKey(Size, on_delete=models.CASCADE, related_name="tires")
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="tires")
    region = models.ForeignKey(Country, on_delete=models.CASCADE, related_name="tires")
    price = models.BigIntegerField()
    discount = models.DecimalField(max_digits=4, decimal_places=0, default=0)
    quantity = models.PositiveIntegerField()
    car = models.ManyToManyField(Car, related_name="tires" , null=True , blank=True)
    image = models.ImageField(upload_to="tires/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    def total_price(self):
        if self.discount > 0:
            return self.price - (self.price * self.discount / 100)
        return self.price

    def __str__(self):
        return f"{self.brand} - {self.group} - {self.size}"

    class Meta:
        verbose_name = "لاستیک"
        verbose_name_plural = "لاستیک  ها"


class Favorite(models.Model) :
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='favorites')
    tire = models.ForeignKey('Tire', on_delete=models.CASCADE, related_name='favorited_by')
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'tire')
        verbose_name = "ذخیره شده"
        verbose_name_plural = "ذخیره شده ها"

    def __str__(self):
        return f"{self.user} - {self.tire}"

