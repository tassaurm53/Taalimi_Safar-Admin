from django.db import models
from deep_translator import GoogleTranslator

# TRANSLATION FUNCTION
def quick_translate(text, target):
    if not text:
        return ""

    try:
        translator = GoogleTranslator(source="auto", target=target)
        return translator.translate(text)
    except Exception:
        return text


# DIPLOMA CATEGORY
class DiplomaCategory(models.Model):

    name = models.CharField(max_length=255)
    name_hi = models.CharField(max_length=255, blank=True)
    name_ur = models.CharField(max_length=255, blank=True)

    icon = models.ImageField(upload_to="diploma/category_icons/", blank=True, null=True)

    def save(self, *args, **kwargs):

        if self.name:
            self.name_hi = quick_translate(self.name, "hi")
            self.name_ur = quick_translate(self.name, "ur")

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


# DIPLOMA PROGRAM

class DiplomaProgram(models.Model):

    category = models.ForeignKey(
        DiplomaCategory,
        related_name="programs",
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=255, blank=True)
    name_hi = models.CharField(max_length=255, blank=True)
    name_ur = models.CharField(max_length=255, blank=True)

    thumbnail = models.ImageField(upload_to="diploma/programs/", blank=True, null=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    eligibility = models.TextField(blank=True)
    eligibility_hi = models.TextField(blank=True)
    eligibility_ur = models.TextField(blank=True)

    admission_process = models.TextField(blank=True)
    admission_process_hi = models.TextField(blank=True)
    admission_process_ur = models.TextField(blank=True)

    career_opportunities = models.TextField(blank=True)
    career_opportunities_hi = models.TextField(blank=True)
    career_opportunities_ur = models.TextField(blank=True)

    duration = models.CharField(max_length=100, blank=True)

    fees = models.CharField(max_length=100, blank=True)

    # Institute Details (direct program ke andar)
    institute_name = models.CharField(max_length=255)
    institute_city = models.CharField(max_length=255)
    institute_state = models.CharField(max_length=255)
    institute_website = models.URLField(blank=True)

    apply_link = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):

        if self.name:
            self.name_hi = quick_translate(self.name, "hi")
            self.name_ur = quick_translate(self.name, "ur")

        if self.description:
            self.description_hi = quick_translate(self.description, "hi")
            self.description_ur = quick_translate(self.description, "ur")

        if self.eligibility:
            self.eligibility_hi = quick_translate(self.eligibility, "hi")
            self.eligibility_ur = quick_translate(self.eligibility, "ur")

        if self.admission_process:
            self.admission_process_hi = quick_translate(self.admission_process, "hi")
            self.admission_process_ur = quick_translate(self.admission_process, "ur")

        if self.career_opportunities:
            self.career_opportunities_hi = quick_translate(self.career_opportunities, "hi")
            self.career_opportunities_ur = quick_translate(self.career_opportunities, "ur")

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


# DIPLOMA RESOURCE

class DiplomaResource(models.Model):

    program = models.ForeignKey(
        DiplomaProgram,
        related_name="resources",
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=255)

    file = models.FileField(upload_to="diploma/resources/", blank=True, null=True)

    link = models.URLField(blank=True)

    def __str__(self):
        return self.title
    


# DIPLOMA INSTITUTE

class DiplomaInstitute(models.Model):

    program = models.ForeignKey(
        DiplomaProgram,
        related_name="institutes",
        on_delete=models.CASCADE
    )

    institute_name = models.CharField(max_length=255)
    institute_city = models.CharField(max_length=255)
    institute_state = models.CharField(max_length=255)
    institute_website = models.URLField(blank=True)

    def __str__(self):
        return self.institute_name