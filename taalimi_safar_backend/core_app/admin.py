from django.contrib import admin
from .models import FeatureControl

@admin.register(FeatureControl)
class FeatureControlAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_enabled', 'requires_auth')
    list_filter = ('is_enabled', 'requires_auth')