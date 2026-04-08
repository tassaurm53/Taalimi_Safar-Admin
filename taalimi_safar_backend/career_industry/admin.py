from django.contrib import admin
from .models import *


class CareerPathInline(admin.TabularInline):
    model = CareerPath
    extra = 1

class CareerRoadmapInline(admin.TabularInline):
    model = CareerRoadmap
    extra = 1

class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1

class ToolInline(admin.TabularInline):
    model = Tool
    extra = 1

class LearningPlatformInline(admin.TabularInline):
    model = LearningPlatform
    extra = 1

class HiringCityInline(admin.TabularInline):
    model = HiringCity
    extra = 1

class ResourceInline(admin.TabularInline):
    model = ProgramResource
    extra = 1


class FAQInline(admin.TabularInline):
    model = IndustryProgramFAQ
    extra = 1


@admin.register(IndustryProgram)
class IndustryProgramAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "category",
        "demand_level",
        "is_featured",
        "is_active"
    )

    fieldsets = (

        ("Basic Info", {
            "fields": (
                "category",
                "title",
                "title_hi",
                "title_ur",
                "link",
                "demand_level",
                "image",
                "is_featured",
                "is_active",
            )
        }),

        ("General Info", {
            "fields": (
                "overview",
                "overview_hi",
                "overview_ur",
                "description",
                "description_hi",
                "description_ur",
                "duration",
                "duration_hi",
                "duration_ur",
            )
        }),

        ("Career Details", {
            "fields": (
                "eligibility",
                "eligibility_hi",
                "eligibility_ur",
                "future_scope",
                "future_scope_hi",
                "future_scope_ur",
                "average_salary",
                "average_salary_hi",
                "average_salary_ur",
            )
        }),

    )

    inlines = [
        CareerPathInline,
        CareerRoadmapInline,
        SkillInline,
        ToolInline,
        LearningPlatformInline,
        HiringCityInline,
        ResourceInline,
        FAQInline
    ]


@admin.register(IndustryCategory)
class IndustryCategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "is_active",
    )

    search_fields = (
        "name",
        "name_hi",
        "name_ur"
    )