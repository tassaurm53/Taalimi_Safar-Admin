from django.contrib import admin
from .models import Resource

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_login_required', 'download_count')
    list_filter = ('is_login_required',)
    search_fields = ('title',)