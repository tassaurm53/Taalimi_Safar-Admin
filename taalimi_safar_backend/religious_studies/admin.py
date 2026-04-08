from django.contrib import admin
from .models import Religion, ReligiousProgram, ReligiousProgramSection, ReligiousProgramVideo, ReligiousProgramReference, ReligiousProgramFAQ

@admin.register(Religion)
class ReligionAdmin(admin.ModelAdmin):
    list_display = ("name", "name_hi", "name_ur")

class ProgramSectionInline(admin.StackedInline):
    model = ReligiousProgramSection
    extra = 1
    

class ProgramVideoInline(admin.TabularInline):
    model = ReligiousProgramVideo
    extra = 1

class ProgramReferenceInline(admin.TabularInline):
    model = ReligiousProgramReference
    extra = 1

class ProgramFAQInline(admin.StackedInline):
    model = ReligiousProgramFAQ
    extra = 1

@admin.register(ReligiousProgram)
class ReligiousProgramAdmin(admin.ModelAdmin):
    list_display = ("program_name", "religion")
    list_filter = ("religion",)
    search_fields = ("program_name",)
    
    inlines = [ProgramSectionInline, ProgramFAQInline,ProgramVideoInline, ProgramReferenceInline]

    fieldsets = (
        ("Basic Info", {"fields": ("religion", "program_name", "image", "slug")}),
        ("Content", {"fields": ("description",)}),
        ("Translations (Auto-filled)", {
            "classes": ("collapse",), 
            "fields": ("program_name_hi", "program_name_ur", "description_hi", "description_ur")
        }),
    )