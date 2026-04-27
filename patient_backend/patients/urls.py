from django.urls import path
from . import views

urlpatterns = [
    path('register-patient/', views.register_patient, name='register_patient'),
    path('patients/', views.get_patients, name='get_patients'),   # <-- new line
]