from django.contrib import admin

from AccountApp.models import Doctor, Patient, Specialty, User
from AppointmentApp.models import Appointment
from django.contrib.auth.admin import UserAdmin

# Register your models here.
#admin.site.register(User)
@admin.register(User)
class UserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + ((
        "Informations",{
            'fields':('email','first_name','last_name')
        }),
    )
@admin.action(description='make them confirmed')
def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')
class AppointmentPer(admin.StackedInline):
   model = Appointment
   extra = 1
class DoctorPer(admin.ModelAdmin):
    inlines = [AppointmentPer]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)

        return super().save_model(request, obj, form, change)
class PatientPer(admin.ModelAdmin):
    inlines = [AppointmentPer]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)

        return super().save_model(request, obj, form, change)    
admin.site.register(Doctor,DoctorPer)
admin.site.register(Patient,PatientPer)
admin.site.register(Specialty)
