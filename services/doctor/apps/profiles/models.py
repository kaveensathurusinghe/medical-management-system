from django.db import models

class DoctorProfile(models.Model):
    # This will link to your Auth service later
    user_id = models.CharField(max_length=100, unique=True)  # Will store UUID from auth
    
    specialization = models.CharField(max_length=100)
    license_number = models.CharField(max_length=50, unique=True)
    years_experience = models.IntegerField()
    bio = models.TextField(blank=True)
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    
    # Contact info
    phone = models.CharField(max_length=15)
    alternative_phone = models.CharField(max_length=15, blank=True)
    
    # Verification status
    is_verified = models.BooleanField(default=False)
    verified_by = models.CharField(max_length=100, blank=True)
    verified_at = models.DateTimeField(null=True, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Dr. {self.user_id} - {self.specialization}"
    