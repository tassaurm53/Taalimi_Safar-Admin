from django.contrib import admin
from .models import ScholarshipCategory, ScholarshipType, Scholarship

# ---------------- CATEGORY ADMIN ----------------
@admin.register(ScholarshipCategory)
class ScholarshipCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "name_hi", "name_ur")
    search_fields = ("name",)

# ---------------- TYPE ADMIN ----------------
@admin.register(ScholarshipType)
class ScholarshipTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "name_hi", "name_ur")
    search_fields = ("name",)

# ---------------- SCHOLARSHIP ADMIN ----------------
@admin.register(Scholarship)
class ScholarshipAdmin(admin.ModelAdmin):
    list_display = ("title", "provider_name", "category", "status", "last_date")
    list_filter = ("status", "category", "scholarship_type", "gender", "application_mode")
    search_fields = ("title", "title_hi", "title_ur", "provider_name")
    
    # This creates a beautiful dual-box selection UI for ManyToMany fields!
    filter_horizontal = ("eligible_courses", "eligible_states")

    fieldsets = (
        ("Basic Information", {
            "fields": (
                "title",
                "provider_name",
                "category",
                "scholarship_type",
                "scholarship_amount",
                "official_link",
            )
        }),
        ("Status & Dates", {
            "fields": (
                "status",
                "application_mode",
                "application_start_date",
                "last_date",
                "correction_date",
            )
        }),
        ("Eligibility & Criteria", {
            "fields": (
                "gender",
                "min_income",
                "max_income",
                "eligible_courses",
                "eligible_states",
            )
        }),
        ("Main Details (English)", {
            "fields": (
                "description",
                "documents_required",
                "eligibility",
                "benefits",
            )
        }),
        ("Hindi Translations", {
            "classes": ("collapse",), # Makes this section collapsible to save space!
            "fields": (
                "title_hi",
                "provider_name_hi",
                "scholarship_amount_hi",
                "description_hi",
                "documents_required_hi",
                "eligibility_hi",
                "benefits_hi",
            )
        }),
        ("Urdu Translations", {
            "classes": ("collapse",), # Makes this section collapsible to save space!
            "fields": (
                "title_ur",
                "provider_name_ur",
                "scholarship_amount_ur",
                "description_ur",
                "documents_required_ur",
                "eligibility_ur",
                "benefits_ur",
            )
        }),
    )