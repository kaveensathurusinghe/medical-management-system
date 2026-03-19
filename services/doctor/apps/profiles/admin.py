from django.contrib import admin
from .models import DoctorProfile

@admin.register(DoctorProfile)
class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ['user_id', 'specialization', 'is_verified', 'created_at']
    list_filter = ['specialization', 'is_verified']
    search_fields = ['user_id', 'license_number']