from django.db import models
from core.models import State
from academics.models import Course
from core.utils import auto_translate_model_fields

class JobCategory(models.Model):
    JOB_SECTOR_CHOICES = [
        ("Government", "Government Job"),
        ("Private", "Private Job"),
    ]
    sector = models.CharField(max_length=20, choices=JOB_SECTOR_CHOICES, default="Private")
    name = models.CharField(max_length=100)
    name_hi = models.CharField(max_length=100, blank=True, null=True)
    name_ur = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        verbose_name_plural = "Job Categories"

    def __str__(self):
        return f"{self.name} ({self.get_sector_display()})"

class Job(models.Model):
    JOB_TYPE_CHOICES = [
        ("Full-time", "Full Time"),
        ("Part-time", "Part Time"),
        ("Contract", "Contract"),
        ("Internship", "Internship"),
        ("Freelance", "Freelance"),
    ]

    # --- Basic Details (Matching Kotlin Job Data Class) ---
    title = models.CharField(max_length=200, null=True, blank=True)
    
    category = models.ForeignKey(
        JobCategory, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="jobs"
    )

    organization_name = models.CharField(max_length=200, null=True, blank=True)
    organization_logo = models.ImageField(upload_to="job_logos/", blank=True, null=True)
    domain = models.CharField(max_length=200, blank=True, null=True)
    job_type = models.CharField(max_length=100, choices=JOB_TYPE_CHOICES, default="Full-time")
    job_shift = models.CharField(max_length=100, blank=True, null=True)
    location = models.CharField(max_length=200, blank=True, null=True)
    
    # We use location_state for the Relation, but your API Serializer 
    # should return 'location_state_name' as a String for Kotlin.
    location_state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    
    is_remote = models.BooleanField(default=False)
    experience_required = models.CharField(max_length=100, null=True, blank=True)
    salary_or_payscale = models.CharField(max_length=100, null=True, blank=True)
    total_vacancies = models.PositiveIntegerField(null=True, blank=True)
    skills_required = models.TextField(null=True, blank=True)
    
    # Many-to-Many stays in Django but usually converted to a List in Kotlin
    eligible_courses = models.ManyToManyField(Course, related_name="eligible_jobs", blank=True)
    
    posted_date = models.DateField(null=True, blank=True)

    # --- Job Description ---
    job_description = models.TextField(blank=True, null=True)
    responsibilities = models.TextField(blank=True, null=True)
    selection_process = models.TextField(blank=True, null=True)

    # --- Application ---
    application_mode = models.CharField(max_length=50, blank=True, null=True)
    apply_link_or_email = models.CharField(max_length=255, blank=True, null=True)
    last_date_to_apply = models.DateField(null=True, blank=True)
    official_website = models.URLField(null=True, blank=True)

    # --- Documents ---
    resume_required = models.BooleanField(default=True)
    portfolio_required = models.BooleanField(default=False)
    cover_letter_required = models.BooleanField(default=False)
    official_notification_pdf = models.FileField(upload_to="job_pdfs/", blank=True, null=True)

    # --- Contact ---
    hr_name = models.CharField(max_length=255, blank=True, null=True)
    contact_email = models.EmailField(blank=True, null=True)
    contact_phone = models.CharField(max_length=20, null=True, blank=True)

    # --- System ---
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # --- Hindi Translations ---
    title_hi = models.CharField(max_length=200, blank=True, null=True)
    organization_name_hi = models.CharField(max_length=200, blank=True, null=True)
    domain_hi = models.CharField(max_length=200, blank=True, null=True)
    location_hi = models.CharField(max_length=200, blank=True, null=True)
    experience_required_hi = models.CharField(max_length=100, blank=True, null=True)
    salary_or_payscale_hi = models.CharField(max_length=100, blank=True, null=True)
    skills_required_hi = models.TextField(blank=True, null=True)
    job_description_hi = models.TextField(blank=True, null=True)
    responsibilities_hi = models.TextField(blank=True, null=True)
    selection_process_hi = models.TextField(blank=True, null=True)

    # --- Urdu Translations ---
    title_ur = models.CharField(max_length=200, blank=True, null=True)
    organization_name_ur = models.CharField(max_length=200, blank=True, null=True)
    domain_ur = models.CharField(max_length=200, blank=True, null=True)
    location_ur = models.CharField(max_length=200, blank=True, null=True)
    experience_required_ur = models.CharField(max_length=100, blank=True, null=True)
    salary_or_payscale_ur = models.CharField(max_length=100, blank=True, null=True)
    skills_required_ur = models.TextField(blank=True, null=True)
    job_description_ur = models.TextField(blank=True, null=True)
    responsibilities_ur = models.TextField(blank=True, null=True)
    selection_process_ur = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.title or 'Untitled'} - {self.organization_name or 'N/A'}"

    def save(self, *args, **kwargs):
        fields_to_translate = [
            "title", "organization_name", "domain", "location",
            "experience_required", "salary_or_payscale", "skills_required",
            "job_description", "responsibilities", "selection_process"
        ]
        auto_translate_model_fields(self, fields_to_translate)
        super().save(*args, **kwargs)