from django import forms
from django.core.exceptions import ValidationError
from .models import CustomUser

class RegisterForm(forms.Form):
    phone = forms.CharField(max_length=12)
    password1 = forms.CharField()
    password2 = forms.CharField()

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if CustomUser.objects.filter(phone=phone).exists():
            raise ValidationError('این شماره تلفن قبلا ثبت شده است.')
        return phone

    def clean(self):
        cleaned_data = super().clean()
        pw1 = cleaned_data.get('password1')
        pw2 = cleaned_data.get('password2')

        if pw1 and pw2 and pw1 != pw2:
            raise ValidationError('رمز عبور و تکرار آن مطابقت ندارند.')