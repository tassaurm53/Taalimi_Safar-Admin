from django.db import models
from core.utils import auto_translate_model_fields 

class SkillCategory(models.Model):
    CATEGORY_TYPES = (
        ("problem_solving", "Soft Skill - Problem-Solving"),
        ("daily_life", "Daily Life Skills"),
        ("manual_work", "Skilled Manual Work"),
        ("interpersonal", "Interpersonal & Social Skills"),
        ("leadership", "Leadership & Influence"),
        ("computer", "Computer Skills"),
        ("english", "Communication English"),
    )

    type = models.CharField(max_length=50, choices=CATEGORY_TYPES, unique=True)
    name = models.CharField(max_length=150, help_text="Display name for the category")
    name_hi = models.CharField(max_length=150, blank=True)
    name_ur = models.CharField(max_length=150, blank=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['name'])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.get_type_display()

class SkillProgram(models.Model):
    MODE_CHOICES = (("online", "Online"), ("offline", "Offline"), ("hybrid", "Hybrid"))
    LEVEL_CHOICES = (("beginner", "Beginner"), ("intermediate", "Intermediate"), ("advanced", "Advanced"))

    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name="programs")
    
    image = models.ImageField(upload_to='skills/images/', blank=True, null=True, help_text="Logo or thumbnail")
    provider_name = models.CharField(max_length=200, blank=True, help_text="e.g., NSDC, NGO")
    provider_name_hi = models.CharField(max_length=200, blank=True)
    provider_name_ur = models.CharField(max_length=200, blank=True)
    
    program_link = models.URLField(blank=True, help_text="Link to enroll")

    name = models.CharField(max_length=200)
    name_hi = models.CharField(max_length=200, blank=True)
    name_ur = models.CharField(max_length=200, blank=True)

    mode = models.CharField(max_length=20, choices=MODE_CHOICES)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    
    duration = models.CharField(max_length=100)
    duration_hi = models.CharField(max_length=100, blank=True)
    duration_ur = models.CharField(max_length=100, blank=True)

    overview = models.TextField()
    overview_hi = models.TextField(blank=True)
    overview_ur = models.TextField(blank=True)
    
    eligibility = models.TextField(blank=True, help_text="Who is this for?")
    eligibility_hi = models.TextField(blank=True)
    eligibility_ur = models.TextField(blank=True)

    fees = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, help_text="Leave blank if free")
    placement_support = models.BooleanField(default=False)
    certification_provided = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        fields_to_translate = ['name', 'provider_name', 'duration', 'overview', 'eligibility']
        auto_translate_model_fields(self, fields_to_translate)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class SkillModule(models.Model):
    program = models.ForeignKey(SkillProgram, on_delete=models.CASCADE, related_name="modules")
    order = models.PositiveIntegerField(default=1, help_text="1 for first lesson, 2 for second, etc.")

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True)
    title_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    class Meta:
        ordering = ['order']

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['title', 'description'])
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.order}. {self.title}"