from django.db import models
from core.utils import auto_translate_model_fields

# Internship category
class InternshipCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    image = models.ImageField(upload_to='category_icons/', blank=True, null=True)

    name_hi = models.CharField(max_length=100, blank=True, null=True)
    name_ur = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        verbose_name_plural = "Internship Categories"

    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['name'])
        super().save(*args, **kwargs)

# Internship
class Internship(models.Model):
    INTERNSHIP_TYPE_CHOICE = [("Paid","Paid"), ("Unpaid", "Unpaid")]
    MODE_CHOICE = [("online","online") , ("offline","offline"), ("hybrid","hybrid")]
    YEAR_OF_STUDY_CHOICES = [("1st", "1st Year"),("2nd", "2nd Year"),("3rd", "3rd Year"),("final", "Final Year"),("passout", "Pass-out")]
    APPLICATION_MODE_CHOICES = [("online", "Online"),("email", "Email"),("walkin", "Walk-in")]
    
    # basic detail - Fixed casing and typos
    title = models.CharField(max_length=200) # Changed from Intership_title
    category = models.ForeignKey(InternshipCategory, on_delete=models.SET_NULL, related_name="internships", null=True, blank=True)
    organization_name = models.CharField(max_length=200)
    domain = models.CharField(max_length=200, help_text="IT, MARKETING, HR, ...")
    internship_type = models.CharField(max_length=100, choices=INTERNSHIP_TYPE_CHOICE)
    mode = models.CharField(max_length=100, choices=MODE_CHOICE)
    location = models.CharField(max_length=100)

    # eligibility and course
    who_can_apply = models.CharField(max_length=100, help_text="Students, Freshers, Passout")
    course_required = models.CharField(max_length=100)
    skills_required = models.TextField()
    year_of_study = models.CharField(max_length=10, choices=YEAR_OF_STUDY_CHOICES)
    age_limit = models.PositiveIntegerField(null=True, blank=True)

    # Duration
    duration = models.CharField(max_length=100, help_text="e.g. 8 weeks")
    start_date = models.DateField()

    stipend_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    certificate_provided = models.BooleanField(default=True)
    lor_provided = models.BooleanField(default=False)
    ppo_opportunity = models.BooleanField(default=False)

    responsibilities = models.TextField()
    tools_technologies = models.TextField()
    learning_outcomes = models.TextField()

    application_mode = models.CharField(max_length=20, choices=APPLICATION_MODE_CHOICES)
    application_link_or_email = models.CharField(max_length=255)
    last_date_to_apply = models.DateField()
    selection_process = models.TextField()

    resume_required = models.BooleanField(default=True)
    portfolio_required = models.BooleanField(default=False)
    college_id_required = models.BooleanField(default=False)
    cover_letter_required = models.BooleanField(default=False)
    brochure_pdf = models.FileField(upload_to="internship_pdfs/", blank=True, null=True)

    # contact detail
    hr_name = models.CharField(max_length=255, blank=True)
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=20, null=True, blank=True)
    official_website = models.URLField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Hindi Translation - Added null=True
    title_hi = models.CharField(max_length=200, blank=True, null=True)
    organization_name_hi = models.CharField(max_length=200, blank=True, null=True)
    domain_hi = models.CharField(max_length=200, blank=True, null=True)
    location_hi = models.CharField(max_length=100, blank=True, null=True)
    who_can_apply_hi = models.CharField(max_length=100, blank=True, null=True)
    course_required_hi = models.CharField(max_length=100, blank=True, null=True)
    duration_hi = models.CharField(max_length=100, blank=True, null=True)
    skills_required_hi = models.TextField(blank=True, null=True)
    responsibilities_hi = models.TextField(blank=True, null=True)
    tools_technologies_hi = models.TextField(blank=True, null=True)
    learning_outcomes_hi = models.TextField(blank=True, null=True)
    selection_process_hi = models.TextField(blank=True, null=True)

    # Urdu Translation - Added null=True
    title_ur = models.CharField(max_length=200, blank=True, null=True)
    organization_name_ur = models.CharField(max_length=200, blank=True, null=True)
    domain_ur = models.CharField(max_length=200, blank=True, null=True)
    location_ur = models.CharField(max_length=100, blank=True, null=True)
    who_can_apply_ur = models.CharField(max_length=100, blank=True, null=True)
    course_required_ur = models.CharField(max_length=100, blank=True, null=True)
    duration_ur = models.CharField(max_length=100, blank=True, null=True)
    skills_required_ur = models.TextField(blank=True, null=True)
    responsibilities_ur = models.TextField(blank=True, null=True)
    tools_technologies_ur = models.TextField(blank=True, null=True)
    learning_outcomes_ur = models.TextField(blank=True, null=True)
    selection_process_ur = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.title} - {self.organization_name}"
        
    def save(self, *args, **kwargs):
        fields_to_translate = [
            'title', 'organization_name', 'domain', 'location', 
            'who_can_apply', 'course_required', 'duration', 'skills_required', 
            'responsibilities', 'tools_technologies', 'learning_outcomes', 'selection_process'
        ]
        auto_translate_model_fields(self, fields_to_translate)
        super().save(*args, **kwargs)
        