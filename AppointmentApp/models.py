from django.db import models

# Create your models here.
class Appointment(models.Model):
    reason =models.TextField()
    prescription =models.FileField(upload_to='prescriptions/', null=True, blank=True)
    class Status(models.TextField):
        PENDING = 'Pending', 'EN Attente'
        CONFIRMED = 'Confirmed', '  confirmé'
        CANCELLED = 'Cancelled', 'Annulé'
    status =models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    duration_minutes = models.PositiveIntegerField(default=30)
    Created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    Appointment_date = models.DateTimeField()
    Doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, related_name='appointments')
    Patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, related_name='appointments')



