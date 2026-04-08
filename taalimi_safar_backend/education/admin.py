from django.contrib import admin
from .models import *


class BoardSubjectInline(admin.TabularInline):
    model = BoardSubject
    extra = 1

class ExamPatternInline(admin.TabularInline):
    model = ExamPattern
    extra = 1

class BoardNewsInline(admin.TabularInline):
    model = BoardNews
    extra = 1



class PYQInline(admin.TabularInline):
    model = SchoolPYQ
    extra = 1

class PlatformInline(admin.TabularInline):
    model = LearningPlatform
    extra = 1

class ResourceInline(admin.TabularInline):
    model = SchoolResource
    extra = 1

class FAQInline(admin.TabularInline):
    model = SchoolFAQ
    extra = 1



@admin.register(EducationBoard)
class EducationBoardAdmin(admin.ModelAdmin):

    list_display = ("name", "is_active")

    inlines = [
        BoardSubjectInline,
        ExamPatternInline,
        BoardNewsInline
    ]



@admin.register(SchoolProgram)
class SchoolProgramAdmin(admin.ModelAdmin):

    list_display = ("title", "board", "class_level", "stream", "is_featured")

    fieldsets = (

        ("Basic Info", {
            "fields": (
                "board",
                "title", "title_hi", "title_ur",
                "slug",
                "class_level",
                "stream",
                "image",
                "is_featured",
                "is_active",
            )
        }),

        ("Details", {
            "fields": (
                "overview", "overview_hi", "overview_ur",
                "description", "description_hi", "description_ur",
                "duration", "duration_hi", "duration_ur",
                "eligibility", "eligibility_hi", "eligibility_ur",
                "exam_pattern", "exam_pattern_hi", "exam_pattern_ur",
            )
        }),
    )

    inlines = [
        PYQInline,
        PlatformInline,
        ResourceInline,
        FAQInline
    ]