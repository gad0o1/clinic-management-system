from django.urls import path
from . import views

urlpatterns = [
    path('editQueue/', views.queueCrud, name='editQueue'),
    path('registerAppointment/', views.registerAppointment, name='registerAppointment'),
    path('finish-consultation/<int:appointment_id>/', views.finish_consultation, name='finish_consultation')
]