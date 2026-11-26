from django.contrib import admin
from .models import Appointment

# Register your models here.
#admin.site.register(Appointment)
#personalisation de l'affichage de l'admin pour le model Appointment
@admin.action(description='make them confirmed')
def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions = [confirm_appointment]
    list_display = ( 'reason', 'status', 'duration_minutes', 'Appointment_date', )
    list_filter = ('status', 'Doctor', 'Appointment_date')
    list_editable = ('status',)
    search_fields = ('reason', 'Doctor__username', 'Patient__username')
    ordering = ('-Appointment_date',)
    readonly_fields = ('Created_at', 'updated_at')
    fieldsets = (
        ('Description', {
            'fields': ('reason', 'prescription', 'status')
        }),
        ('Date +Duration', {
            'fields': ('Appointment_date', 'duration_minutes')
        }),
        ('Patients/Doctors', {
            'fields': ('Doctor', 'Patient') 
        }),  
        ('Planification', {
            'fields': ('Created_at', 'updated_at') 
        })
    )