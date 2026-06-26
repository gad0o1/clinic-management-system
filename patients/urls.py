from django.urls import path
from . import views

urlpatterns = [
    path('all/', views.getall, name='all_patients'),
    path('<int:pk>/', views.patient_detail, name='patient_detail'),
    path('patientDataReception/', views.patientDataReception, name='patientDataReception'),
]
