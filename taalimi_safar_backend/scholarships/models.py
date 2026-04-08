from django.db import models
from deep_translator import GoogleTranslator
from django.utils import timezone
from core.models import State
from academics.models import Course

def quick_trans(text, target_lang):
    if not text: 
        return ""
    try:
        return GoogleTranslator(source='auto', target=target_lang).translate(text)
    except Exception as e:
        print(f"Translation Error ({target_lang}): {e}")
        return text

class ScholarshipCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    image = models.ImageField(upload_to='category_icons/', blank=True, null=True)
    name_hi = models.CharField(max_length=100, blank=True)
    name_ur = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.name:
            if not self.name_hi:
                self.name_hi = quick_trans(self.name, 'hi')
            if not self.name_ur:
                self.name_ur = quick_trans(self.name, 'ur')
        super().save(*args, **kwargs)

class ScholarshipType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    image = models.ImageField(upload_to='type_icons/', blank=True, null=True)
    name_hi = models.CharField(max_length=100, blank=True)
    name_ur = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.name:
            if not self.name_hi:
                self.name_hi = quick_trans(self.name, 'hi')
            if not self.name_ur:
                self.name_ur = quick_trans(self.name, 'ur')
        super().save(*args, **kwargs)

class Scholarship(models.Model):
   
    GENDER_CHOICES = [("Male", "Male"), ("Female", "Female"), ("Both", "Both"), ("Other", "Other")]
    STATUS_CHOICES = [("Upcoming", "Upcoming"), ("Active", "Active"), ("Closed", "Closed")]
    APPLICATION_MODE = [("Online", "Online"), ("Offline", "Offline"), ("Both", "Both")]

    title = models.CharField(max_length=200)
    category = models.ForeignKey(ScholarshipCategory, on_delete=models.SET_NULL, related_name="scholarships", null=True, blank=True)
    scholarship_type = models.ForeignKey(ScholarshipType, on_delete=models.SET_NULL, related_name="scholarships", null=True, blank=True)
    provider_name = models.CharField(max_length=200)
    scholarship_amount = models.CharField(max_length=100)
    application_start_date = models.DateField(null=True, blank=True)
    last_date = models.DateField(null=True, blank=True)
    correction_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Upcoming")
    application_mode = models.CharField(max_length=20, choices=APPLICATION_MODE, default="Online")
    min_income = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    max_income = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES, default="Both")
    eligible_courses = models.ManyToManyField(Course, blank=True)
    eligible_states = models.ManyToManyField(State, blank=True)
    official_link = models.URLField(blank=True)
    description = models.TextField()
    documents_required = models.TextField(blank=True)
    eligibility = models.TextField(blank=True)
    benefits = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # Translation Fields
    title_hi = models.CharField(max_length=200, blank=True)
    provider_name_hi = models.CharField(max_length=200, blank=True)
    scholarship_amount_hi = models.CharField(max_length=100, blank=True)
    description_hi = models.TextField(blank=True, verbose_name="Description (Hindi)")
    documents_required_hi = models.TextField(blank=True, verbose_name="Documents (Hindi)")
    eligibility_hi = models.TextField(blank=True, verbose_name="Eligibility (Hindi)")
    benefits_hi = models.TextField(blank=True, verbose_name="Benefits (Hindi)")
    
    title_ur = models.CharField(max_length=200, blank=True)
    provider_name_ur = models.CharField(max_length=200, blank=True)
    scholarship_amount_ur = models.CharField(max_length=100, blank=True)
    description_ur = models.TextField(blank=True, verbose_name="Description (Urdu)")
    documents_required_ur = models.TextField(blank=True, verbose_name="Documents (Urdu)")
    eligibility_ur = models.TextField(blank=True, verbose_name="Eligibility (Urdu)")
    benefits_ur = models.TextField(blank=True, verbose_name="Benefits (Urdu)")

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        # Hindi Automation
        if self.title and not self.title_hi: self.title_hi = quick_trans(self.title, 'hi')
        if self.provider_name and not self.provider_name_hi: self.provider_name_hi = quick_trans(self.provider_name, 'hi')
        if self.description and not self.description_hi: self.description_hi = quick_trans(self.description, 'hi')
        if self.documents_required and not self.documents_required_hi: self.documents_required_hi = quick_trans(self.documents_required, 'hi')
        if self.eligibility and not self.eligibility_hi: self.eligibility_hi = quick_trans(self.eligibility, 'hi')
        if self.benefits and not self.benefits_hi: self.benefits_hi = quick_trans(self.benefits, 'hi')

        # Urdu Automation
        if self.title and not self.title_ur: self.title_ur = quick_trans(self.title, 'ur')
        if self.provider_name and not self.provider_name_ur: self.provider_name_ur = quick_trans(self.provider_name, 'ur')
        if self.description and not self.description_ur: self.description_ur = quick_trans(self.description, 'ur')
        if self.documents_required and not self.documents_required_ur: self.documents_required_ur = quick_trans(self.documents_required, 'ur')
        if self.eligibility and not self.eligibility_ur: self.eligibility_ur = quick_trans(self.eligibility, 'ur')
        if self.benefits and not self.benefits_ur: self.benefits_ur = quick_trans(self.benefits, 'ur')

        super().save(*args, **kwargs)