from django.db import models
from core.utils import auto_translate_model_fields
from core.models import State  # 👈 Importing your State model from the core app!

class SchemeCategory(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="Central government, NGO")
    image = models.ImageField(upload_to='scheme_categories/', blank=True, null=True)

    name_hi = models.CharField(max_length=100, blank=True)
    name_ur = models.CharField(max_length=100, blank=True)

    class Meta:
        verbose_name_plural = "Scheme Categories"
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['name'])
        super().save(*args, **kwargs)

class Scheme(models.Model):
    STATUS_CHOICES = [("Active", "Active"), ("Closed", "Closed"), ("Upcoming", "Upcoming")]

    title = models.CharField(max_length=255)
    category = models.ForeignKey(SchemeCategory, on_delete=models.SET_NULL, related_name="schemes", null=True, blank=True)
    scheme_image = models.ImageField(upload_to='schemes/images/', blank=True, null=True, help_text="Emblem or banner for the scheme")
    introduced_by = models.CharField(max_length=200, help_text="eg. Ministry of Health, State Government")
    
    
    state = models.ForeignKey(
        State, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="schemes",
        help_text="Select a state from the dropdown. Leave blank if Central/National."
    )
    
    target_audience = models.CharField(max_length=200, blank=True, help_text="e.g., Farmers, Students, Women")
    description = models.TextField()
    benefits = models.TextField(blank=True, help_text="What does the user get?")
    eligibility = models.TextField(blank=True, help_text="Who can apply?") 
    documents_required = models.TextField(blank=True)
    application_process = models.TextField(blank=True, help_text="Steps to apply")
    
    helpline_number = models.CharField(max_length=50, blank=True, help_text="Toll-free or support number")
    brochure_pdf = models.FileField(upload_to='schemes/brochures/', blank=True, null=True, help_text="Official guidelines PDF")
    official_link = models.URLField(blank=True, help_text="Link to the official Scheme website")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Active")
    launch_date = models.DateField(null=True, blank=True)
    last_date_to_apply = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True, help_text="Uncheck to hide from the app")
    created_at = models.DateField(auto_now_add=True)

    title_hi = models.CharField(max_length=255, blank=True)
    introduced_by_hi = models.CharField(max_length=200, blank=True)
    target_audience_hi = models.CharField(max_length=200, blank=True)
    description_hi = models.TextField(blank=True, verbose_name="Description (Hindi)")
    benefits_hi = models.TextField(blank=True, verbose_name="Benefits (Hindi)")
    eligibility_hi = models.TextField(blank=True, verbose_name="Eligibility (Hindi)")
    documents_required_hi = models.TextField(blank=True, verbose_name="Documents (Hindi)")
    application_process_hi = models.TextField(blank=True, verbose_name="Application Process (Hindi)")

   
    title_ur = models.CharField(max_length=255, blank=True)
    introduced_by_ur = models.CharField(max_length=200, blank=True)
    target_audience_ur = models.CharField(max_length=200, blank=True)
    description_ur = models.TextField(blank=True, verbose_name="Description (Urdu)")
    benefits_ur = models.TextField(blank=True, verbose_name="Benefits (Urdu)")
    eligibility_ur = models.TextField(blank=True, verbose_name="Eligibility (Urdu)")
    documents_required_ur = models.TextField(blank=True, verbose_name="Documents (Urdu)")
    application_process_ur = models.TextField(blank=True, verbose_name="Application Process (Urdu)")

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
    
        fields_to_translate = [
            'title', 'introduced_by', 'target_audience', 
            'description', 'benefits', 'eligibility', 
            'documents_required', 'application_process'
        ]
        auto_translate_model_fields(self, fields_to_translate)      
        super().save(*args, **kwargs)