from django.db import models

# Create your models here.
class Appointment(models.Model):
    reason =models.TextField()
    prescription =models.FileField(upload_to='prescriptions/', null=True, blank=True)
    class Status(models.TextChoices):
       PENDING = "PENDING", "En attente"
       CONFIRMED = "CONFIRMED", "Confirmé"
       CANCELLED = "CANCELLED", "Annulé"
    status =models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    duration_minutes = models.PositiveIntegerField(default=30)
    Created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    Appointment_date = models.DateTimeField()
    Doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, related_name='appointments')
    Patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, related_name='appointments')
def clean(self):
        modified_date=self._state.adding or (
            Appointment.objects.filter(
                pk=self.pk,appointment_date=self.appointment_date
            ).exists()
        )
        if modified_date and self.appointment_date <= timezone.now():
            raise ValidationError("la date du rdv doit être supérieure à la date d'aujourd'hui")    
        class Meta:
         ordering=["-appointment_date"]
         constraints=[
            models.UniqueConstraint(
                fields=["doctor","appointment_date"],
                name="unicite_patient-doctor-date",
                violation_error_message="ce docteur possède un rdv avec cette date"      
            )
        ]
         def __str__(self):
            return f"le rdv est pour la raison {self.reason}"


