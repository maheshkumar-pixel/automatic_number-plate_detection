from django.contrib import admin
from .models import Vehicle

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = (
        'vehicle_number',
        'owner',
        'model',
        'fuel_type',
        'rc_number',
        'vehicle_type',
        'wheelers',
        'year_of_registration'
    )
    
    list_filter = (
        'model',
        'fuel_type',
        'owner_type',
        'vehicle_type',
        'wheelers',
        'year_of_registration',
        'rto_office',
    )
    
    search_fields = (
        'vehicle_number',
        'owner',
        'rc_number',
        'engine_number',
        'contact_number',
        'rto_office',
    )
    
    ordering = ('-year_of_registration',)
    readonly_fields = ('vehicle_number',)  # So admins don't overwrite OCR results manually
