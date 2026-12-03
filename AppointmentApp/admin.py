from datetime import timedelta
from django.utils import timezone

from django.contrib import admin
from .models import Appointment

# Register your models here.
# admin.site.register(Appointment)

# personnalisation de l'affichage de l'admin pour le model Appointment

@admin.action(description='make them confirmed')
def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


class DateAppointmentFilter(admin.SimpleListFilter):
    title = "date du rdv"
    parameter_name = 'filter'

    def lookups(self, request, model_admin):
        return [
            ('today', 'Today'),
            ('upcoming', 'Upcoming app'),
            ('week', 'this week'),
        ]

    def queryset(self, request, queryset):
        today = timezone.now()

        if self.value() == 'today':
            return queryset.filter(Appointment_date__date=today.date())

        if self.value() == 'upcoming':
            return queryset.filter(Appointment_date__gt=today)

        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=7)
            return queryset.filter(
                Appointment_date__range=(start, end)
            )

        return queryset


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    actions = [confirm_appointment]

    list_display = ('reason', 'status', 'duration_minutes', 'Appointment_date')

    list_filter = ('status', 'Doctor', 'Appointment_date', DateAppointmentFilter)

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