from django.db import models

class Clinic(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()

    # Geolocation
    latitude = models.FloatField()
    longitude = models.FloatField()

    # Contact
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)

    # Operating hours as JSON
    operating_hours = models.JSONField(default=dict)

    # Facilities as JSON list
    facilities = models.JSONField(default=list)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class ClinicDoctor(models.Model):
    clinic = models.ForeignKey(Clinic, on_delete=models.CASCADE)
    doctor_id = models.CharField(max_length=100)  # References auth user

    # Doctor's schedule at this clinic
    available_days = models.JSONField(default=list)      # e.g. ["monday", "wednesday"]
    available_from = models.TimeField(null=True, blank=True)
    available_to = models.TimeField(null=True, blank=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ['clinic', 'doctor_id']

    def __str__(self):
        return f"{self.doctor_id} at {self.clinic.name}"