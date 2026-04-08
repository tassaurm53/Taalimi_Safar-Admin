from django.contrib import admin
from .models import (
    SkillCategory,
    SkillProgram,
    SkillModule,
)


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ("type", "name", "name_hi", "name_ur")
    search_fields = ("name", "type")


class SkillModuleInline(admin.StackedInline):
    model = SkillModule
    extra = 1
    fieldsets = (
        ("Module Content", {
            "fields": (
                "order", 
                "title",
                "title_hi", 
                "title_ur", 
                "description",
                "description_hi", 
                "description_ur",
                )
        }),
       
    )

@admin.register(SkillProgram)
class SkillProgramAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "category",
        "provider_name",
        "mode",
        "level",
        "duration",
        "fees",
        "placement_support",
    )

    list_filter = ("category", "mode", "level", "placement_support", "certification_provided")
    search_fields = ("name", "name_hi", "name_ur", "provider_name")

    fieldsets = (
        ("Basic Info", {
            "fields": (
                "category",
                "name",
                "provider_name",
                "image",
                "program_link",
                "mode",
                "level",
                "duration",
            )
        }),

        ("Description & Content", {
            "fields": (
                "overview",
                "eligibility",
            )
        }),

        ("Additional Info", {
            "fields": (
                "fees",
                "placement_support",
                "certification_provided",
            )
        }),

        ("Hindi Translations", {
            "classes": ("collapse",),
            "fields": (
                "name_hi",
                "provider_name_hi",
                "duration_hi",
                "overview_hi",
                "eligibility_hi",
            )
        }),

        ("Urdu Translations", {
            "classes": ("collapse",),
            "fields": (
                "name_ur",
                "provider_name_ur",
                "duration_ur",
                "overview_ur",
                "eligibility_ur",
            )
        }),
    )

    inlines = [SkillModuleInline]