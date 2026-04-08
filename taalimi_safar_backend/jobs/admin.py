from django.contrib import admin
from .models import Job, JobCategory


@admin.register(JobCategory)
class JobCategoryAdmin(admin.ModelAdmin):

    list_display = ("name", "sector")
    list_filter = ("sector",)
    search_fields = ("name",)

    fieldsets = (
        ("Category Details", {
            "fields": ("sector", "name")
        }),
        ("Translations", {
            "fields": ("name_hi", "name_ur")
        }),
    )


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "organization_name",
        "category",
        "job_type",
        "location_state",
        "last_date_to_apply",
        "is_active"
    )

    list_filter = (
        "category",
        "job_type",
        "job_shift",
        "is_remote",
        "location_state",
        "is_active",
        "application_mode",
    )

    search_fields = (
        "title",
        "organization_name",
        "domain",
        "skills_required",
        "job_description",
    )

    filter_horizontal = ("eligible_courses",)

    date_hierarchy = "posted_date"

    fieldsets = (

        ("Basic Details", {
            "fields": (
                "title",
                "category",
                "organization_name",
                "organization_logo",
                "official_notification_pdf",  # 👈 Added your optional PDF here!
                "domain",
                "job_type",
                "job_shift",
            )
        }),

        ("Location", {
            "fields": (
                "location",
                "location_state",
                "is_remote",
            )
        }),

        ("Job Information", {
            "fields": (
                "experience_required",
                "salary_or_payscale",
                "total_vacancies",
                "skills_required",
                "eligible_courses",
                "posted_date",
            )
        }),

        ("Job Description", {
            "fields": (
                "job_description",
                "responsibilities",
                "selection_process",
            )
        }),

        ("Application", {
            "fields": (
                "application_mode",
                "apply_link_or_email",
                "last_date_to_apply",
            )
        }),

        ("Documents Required", {
            "fields": (
                "resume_required",
                "portfolio_required",
                "cover_letter_required",
            )
        }),

        ("Contact Information", {
            "fields": (
                "hr_name",
                "contact_email",
                "contact_phone",
                "official_website",
            )
        }),

        ("System Settings", {
            "fields": (
                "is_active",
                "created_at",
                "updated_at",
            )
        }),

        ("Hindi Translations", {
            "classes": ("collapse",),
            "fields": (
                "title_hi",
                "organization_name_hi",
                "domain_hi",
                "location_hi",
                "experience_required_hi",
                "salary_or_payscale_hi",
                "skills_required_hi",
                "job_description_hi",
                "responsibilities_hi",
                "selection_process_hi",
            )
        }),

        ("Urdu Translations", {
            "classes": ("collapse",),
            "fields": (
                "title_ur",
                "organization_name_ur",
                "domain_ur",
                "location_ur",
                "experience_required_ur",
                "salary_or_payscale_ur",
                "skills_required_ur",
                "job_description_ur",
                "responsibilities_ur",
                "selection_process_ur",
            )
        }),

    )

    readonly_fields = ("created_at", "updated_at")