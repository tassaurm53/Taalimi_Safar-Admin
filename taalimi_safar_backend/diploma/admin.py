from django.contrib import admin
from .models import (
    DiplomaCategory,
    DiplomaProgram,
    DiplomaResource,
    DiplomaInstitute
)


# ----------------------------
# RESOURCE INLINE
# ----------------------------

class DiplomaResourceInline(admin.TabularInline):

    model = DiplomaResource
    extra = 1


# ----------------------------
# INSTITUTE INLINE
# ----------------------------

class DiplomaInstituteInline(admin.TabularInline):

    model = DiplomaInstitute
    extra = 1


# ----------------------------
# CATEGORY ADMIN
# ----------------------------

@admin.register(DiplomaCategory)
class DiplomaCategoryAdmin(admin.ModelAdmin):

    list_display = ["name"]

    search_fields = ["name"]


# ----------------------------
# PROGRAM ADMIN
# ----------------------------

@admin.register(DiplomaProgram)
class DiplomaProgramAdmin(admin.ModelAdmin):

    list_display = [
        "name",
        "category",
        "duration",
        "fees",
    ]

    list_filter = ["category"]

    search_fields = ["name"]

    fieldsets = (

        ("Basic Info", {
            "fields": (
                "category",
                "name",
                "name_hi",
                "name_ur",
                "thumbnail"
            )
        }),

        ("Description", {
            "fields": (
                "description",
                "description_hi",
                "description_ur"
            )
        }),

        ("Eligibility", {
            "fields": (
                "eligibility",
                "eligibility_hi",
                "eligibility_ur"
            )
        }),

        ("Admission Process", {
            "fields": (
                "admission_process",
                "admission_process_hi",
                "admission_process_ur"
            )
        }),

        ("Career Opportunities", {
            "fields": (
                "career_opportunities",
                "career_opportunities_hi",
                "career_opportunities_ur"
            )
        }),

        ("Program Details", {
            "fields": (
                "duration",
                "fees",
                "apply_link"
            )
        }),

    )

    inlines = [DiplomaResourceInline, DiplomaInstituteInline]