from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Quote

@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    # What columns to show in the list
    list_display = ('author', 'text_short', 'active', 'created_at')
    
    # Add filters on the right side
    list_filter = ('active', 'created_at')
    
    # Add a search bar
    search_fields = ('text', 'author', 'text_hi', 'text_ur')

    # Helper to shorten long quotes in the list view
    def text_short(self, obj):
        return obj.text[:50] + "..." if len(obj.text) > 50 else obj.text
    text_short.short_description = "Quote Preview"

    # Organize the Edit Form (English first, Translations hidden)
    fieldsets = (
        ('English (Main)', {
            'fields': ('text', 'author', 'active')
        }),
        ('Translations (Auto-Filled)', {
            'fields': ('text_hi', 'text_ur'),
            'classes': ('collapse',), # Click to expand
        }),
    )