from django.contrib import admin

from AccountApp.models import Doctor, Patient, Specialty, User
from AppointmentApp.models import Appointment

# Register your models here.
admin.site.register(User)
@admin.action(description='make them confirmed')
def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')
class AppointmentPer(admin.StackedInline):
   model = Appointment
   extra = 1
class DoctorPer(admin.ModelAdmin):
   inlines = [AppointmentPer]
admin.site.register(Doctor,DoctorPer)
admin.site.register(Patient)
admin.site.register(Specialty)
