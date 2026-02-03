from django.contrib import admin
from .models import Telemetria

@admin.register(Telemetria)
class TelemetriaAdmin(admin.ModelAdmin):
    list_display = ("dispositivo", "temperatura", "tensao", "timestamp")
    list_filter = ("dispositivo",)
    ordering = ("-timestamp",)
