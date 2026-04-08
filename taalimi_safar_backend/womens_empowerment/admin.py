from django.contrib import admin
from .models import (
    WomenCategory,
    WomenProgram,
    ProgramVideo,
    ProgramResource,
    SupportContact,
    SupportOrganization,
    GovernmentScheme,
    WomensEmpowermentFAQ
)

class ProgramVideoInline(admin.TabularInline):
    model = ProgramVideo
    extra = 1


class ProgramResourceInline(admin.TabularInline):
    model = ProgramResource
    extra = 1


class SupportContactInline(admin.TabularInline):
    model = SupportContact
    extra = 1


class SupportOrganizationInline(admin.StackedInline):
    model = SupportOrganization
    extra = 1



class GovernmentSchemeInline(admin.StackedInline):
    model = GovernmentScheme
    extra = 1


class ProgramFAQInline(admin.StackedInline):
    model = WomensEmpowermentFAQ
    extra = 1

@admin.register(WomenProgram)
class WomenProgramAdmin(admin.ModelAdmin):

    list_display = ("id", "title", "category", "duration", "mode", "created_at")
    list_filter = ("category","mode")
    search_fields = ("title",)

    fieldsets = (

        ("Basic Info", {
            "fields": (
                "category",
                "title",
                "title_hi",
                "title_ur",
                "image",
            )
        }),
        ("Program Details",{
            "fields": (
                "duration","duration_hi","duration_ur","mode","mode_hi","mode_ur"
            )
        }),

        ("Description", {
            "fields": (
                "description",
                "description_hi",
                "description_ur",
            )
        }),
    )

    inlines = [
        ProgramVideoInline,
        ProgramResourceInline,
        SupportContactInline,
        SupportOrganizationInline,
        GovernmentSchemeInline,
        ProgramFAQInline,
    ]


@admin.register(WomenCategory)
class WomenCategoryAdmin(admin.ModelAdmin):

    list_display = ("id", "title")
    search_fields = ("title",)