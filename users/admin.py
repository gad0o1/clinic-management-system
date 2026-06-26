from django.contrib import admin
from .models import Clinic, User


admin.site.register(User)
admin.site.register(Clinic)