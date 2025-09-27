from django.urls import path
from .views import ConsultationCreateView


urlpatterns = [
    path('consultation/send', ConsultationCreateView.as_view(), name='consultation_send'),
]