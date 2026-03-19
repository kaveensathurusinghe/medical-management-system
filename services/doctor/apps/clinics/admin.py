from django.contrib import admin
from .models import Clinic, ClinicDoctor

@admin.register(Clinic)
class ClinicAdmin(admin.ModelAdmin):
    list_display = ['name', 'address', 'phone']
    search_fields = ['name', 'address']

@admin.register(ClinicDoctor)
class ClinicDoctorAdmin(admin.ModelAdmin):
    list_display = ['clinic', 'doctor_id', 'is_active']
    list_filter = ['is_active']