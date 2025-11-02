from django.contrib import admin
from .models import Facility, Asset

@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ('name',)  # only include fields that exist in Facility
    # list_filter = ()  # remove if no valid fields

@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ('name', 'facility', 'serial_number')  # only include existing fields
    # list_filter = ()  # remove if no valid fields
