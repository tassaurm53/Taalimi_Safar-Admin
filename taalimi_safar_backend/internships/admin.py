from django.contrib import admin
from .models import Internship, InternshipCategory

@admin.register(InternshipCategory)
class InternshipCategoryAdmin(admin.ModelAdmin):
    # Display translations in the main list view for quick checking
    list_display = ("name", "name_hi", "name_ur")
    search_fields = ("name",)
    fields = ("name", "image", "name_hi", "name_ur")

@admin.register(Internship)
class InternshipAdmin(admin.ModelAdmin):
    # Main list view columns
    list_display = (
        "title", 
        "organization_name", 
        "category", 
        "internship_type", 
        "mode", 
        "last_date_to_apply"
    )

    # Sidebar filters
    list_filter = (
        "internship_type", 
        "mode", 
        "category", 
        "year_of_study", 
        "certificate_provided"
    )

    # Search bar functionality
    search_fields = (
        "title", 
        "organization_name", 
        "location", 
        "domain"
    )

    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("Basic Details", {
            "fields": (
                "title", 
                "category", 
                "organization_name", 
                "domain", 
                "internship_type", 
                "mode", 
                "location"
            )
        }),

        ("Eligibility & Requirements", {
            "fields": (
                "who_can_apply", 
                "course_required", 
                "skills_required", 
                "year_of_study", 
                "age_limit"
            )
        }),

        ("Duration & Benefits", {
            "fields": (
                "duration", 
                "start_date", 
                "stipend_amount", 
                "certificate_provided", 
                "lor_provided", 
                "ppo_opportunity"
            )
        }),

        ("Job Content", {
            "fields": (
                "responsibilities", 
                "tools_technologies", 
                "learning_outcomes", 
                "selection_process"
            )
        }),

        ("Application & Documents", {
            "fields": (
                "application_mode", 
                "application_link_or_email", 
                "last_date_to_apply", 
                "brochure_pdf",
                "resume_required",
                "portfolio_required",
                "college_id_required",
                "cover_letter_required"
            )
        }),

        ("Contact Details", {
            "fields": (
                "hr_name", 
                "contact_email", 
                "contact_phone", 
                "official_website"
            )
        }),

        ("Hindi Translations (Automatic)", {
            "classes": ("collapse",),
            "description": "These fields are automatically populated by the translation engine on save.",
            "fields": (
                "title_hi", "organization_name_hi", "domain_hi", "location_hi",
                "who_can_apply_hi", "course_required_hi", "duration_hi",
                "skills_required_hi", "responsibilities_hi", "tools_technologies_hi",
                "learning_outcomes_hi", "selection_process_hi"
            )
        }),

        ("Urdu Translations (Automatic)", {
            "classes": ("collapse",),
            "description": "These fields are automatically populated by the translation engine on save.",
            "fields": (
                "title_ur", "organization_name_ur", "domain_ur", "location_ur",
                "who_can_apply_ur", "course_required_ur", "duration_ur",
                "skills_required_ur", "responsibilities_ur", "tools_technologies_ur",
                "learning_outcomes_ur", "selection_process_ur"
            )
        }),

        ("Metadata", {
            "fields": ("created_at", "updated_at")
        }),
    )