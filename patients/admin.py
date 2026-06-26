from django.contrib import admin
from .models import patient

@admin.register(patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone_number", "gender", "date_of_birth", "clinic")
    search_fields = ("full_name", "phone_number")
    list_filter = ("gender", "clinic")