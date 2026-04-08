from django.contrib import admin
from .models import *


class ImportantDateInline(admin.TabularInline):
    model = ImportantDate
    extra = 1


class ApplicationStepInline(admin.TabularInline):
    model = ApplicationStep
    extra = 1


class DocumentInline(admin.TabularInline):
    model = RequiredDocument
    extra = 1


class WebsiteInline(admin.TabularInline):
    model = OfficialWebsite
    extra = 1


class FAQInline(admin.TabularInline):
    model = ImportantDateFAQ
    extra = 1


class ExamStageInline(admin.TabularInline):
    model = ExamStage
    extra = 1


class ExamPatternInline(admin.TabularInline):
    model = ExamPattern
    extra = 1


class ProgramSyllabusInline(admin.TabularInline):
    model = ProgramSyllabus
    extra = 1


class PreparationStrategyInline(admin.TabularInline):
    model = PreparationStrategy
    extra = 1


class PreviousPaperInline(admin.TabularInline):
    model = PreviousYearPaper
    extra = 1


class CutoffInline(admin.TabularInline):
    model = Cutoff
    extra = 1


class AttemptInline(admin.TabularInline):
    model = AttemptLimit
    extra = 1


class ReservationInline(admin.TabularInline):
    model = ReservationBenefit
    extra = 1



@admin.register(ImportantProgram)
class ImportantProgramAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "category",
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
                "image",
                "is_featured",
                "is_active"
            )
        }),

        ("General Info", {
            "fields": (
                "overview",
                "overview_hi",
                "overview_ur",
                "description",
                "description_hi",
                "description_ur"
            )
        }),

        ("Eligibility & Selection", {
            "fields": (
                "eligibility",
                "eligibility_hi",
                "eligibility_ur",
                "age_limit",
                "application_fee",
                "selection_process",
                "selection_process_hi",
                "selection_process_ur",
                "official_notification"
            )
        }),
    )

    inlines = [

        # Existing
        WebsiteInline,
        ImportantDateInline,
        ApplicationStepInline,
        DocumentInline,
        ExamStageInline,
        ExamPatternInline,
        ProgramSyllabusInline,
        PreparationStrategyInline,
        PreviousPaperInline,
        CutoffInline,
        AttemptInline,
        ReservationInline,
        FAQInline,
    ]


@admin.register(ImportantCategory)
class ImportantCategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "is_active",
    )

    search_fields = (
        "name",
        "name_hi",
        "name_ur"
    )