from django.contrib import admin
from .models import Scheme, SchemeCategory

@admin.register(SchemeCategory)
class SchemeCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "name_hi", "name_ur")
    search_fields = ("name",)

@admin.register(Scheme)
class SchemeAdmin(admin.ModelAdmin):
    
    list_display = ("title", "category", "introduced_by", "state", "status", "is_active")
    list_filter = ("status", "category", "state", "is_active")
    search_fields = ("title", "introduced_by", "target_audience")

    fieldsets = (
        ("Basic Information", {
            "fields": (
                "title", "category", "scheme_image", 
                "introduced_by", "state", "target_audience", 
                "status", "is_active"
            )
        }),
        ("Dates", {
            "fields": (
                "launch_date", "last_date_to_apply"
            )
        }),
        ("Main Details", {
            "fields": (
                "description", "benefits", "eligibility", 
                "documents_required", "application_process",
            )
        }),
        ("Resources & Links", {
            "fields": (
                "helpline_number", "official_link", "brochure_pdf"
            )
        }),
        ("Hindi Translations", {
            "classes": ("collapse",), 
            "fields": (
                "title_hi", "introduced_by_hi", "target_audience_hi",
                "description_hi", "benefits_hi", "eligibility_hi",
                "documents_required_hi", "application_process_hi",
                
            )
        }),
        ("Urdu Translations", {
            "classes": ("collapse",), 
            "fields": (
                "title_ur", "introduced_by_ur", "target_audience_ur",
                "description_ur", "benefits_ur", "eligibility_ur",
                "documents_required_ur", "application_process_ur",
                
            )
        }),
    )