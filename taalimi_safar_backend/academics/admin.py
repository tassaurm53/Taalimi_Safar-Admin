from django.contrib import admin
from .models import (
    Stream,
    CourseCategory,
    CourseCurriculum,
    College,
    Course
)

# ---------------- CATEGORY ADMIN ----------------
@admin.register(Stream)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "name_hi", "name_ur", "image",)
    
# ---------------- COURSE CATEGORY ADMIN ----------------
@admin.register(CourseCategory)
class CourseCategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)

# ---------------- INLINE CURRICULUM ----------------
class CourseCurriculumInline(admin.TabularInline):
    model = CourseCurriculum
    extra = 1

class CollegeInline(admin.TabularInline):
    model = College
    extra = 1

try:
    from django.contrib.admin.sites import NotRegistered
    admin.site.unregister(Course)
except NotRegistered:
    pass

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    inlines = [CourseCurriculumInline, CollegeInline]
    list_display = ("course_name", "stream",)
    list_filter = ("stream", "course_type")
    
    fieldsets = (
        ("Basic Info", {
            "fields": (
                "course_type",
                "stream",
                "course_name",
                "course_name_hi",
                "course_name_ur",
                "mode",
                "duration",
            )
        }),
        ("Description", {
            "fields": (
                "description",
                "description_hi",
                "description_ur",
                "branches",
                "branches_hi",
                "branches_ur",
            )
        }),
        ("Eligibility", {
            "fields": (
                "eligibility",
                "eligibility_hi",
                "eligibility_ur",
            )
        }),
        ("Admission", {
            "fields": (
                "entrance_exam",
                "cutoff",
                "admission_process",
                "documents_required",
            )
        }),
        ("Career", {
            "fields": (
                "qualification",
                "average_salary",
                "future_scope",
            )
        }),
    )