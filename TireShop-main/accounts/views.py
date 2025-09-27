from django.views import View
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegisterForm
from .models import CustomUser
from django.contrib.auth.views import LoginView
from django.shortcuts import render
from django.views.generic import TemplateView


class RegisterView(View):
    def get(self, request):
        form = RegisterForm()
        return render(request, 'register.html', {'form': form})

    def post(self, request):
        form = RegisterForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data['phone']
            password = form.cleaned_data['password1']
            CustomUser.objects.create_user(phone=phone, password=password)
            messages.success(request, 'ثبت نام موفقیت‌آمیز بود، حالا وارد شوید.')
            return redirect('accounts:login')
        return render(request, 'register.html', {'form': form})

class  CustomLoginView(LoginView):
    template_name = 'login.html'