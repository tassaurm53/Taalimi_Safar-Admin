from django.db import models
from core.utils import auto_translate_model_fields

class WomenCategory(models.Model):

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True)
    title_ur = models.CharField(max_length=200, blank=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ["title"])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title



class WomenProgram(models.Model):

    category = models.ForeignKey(
        WomenCategory,
        on_delete=models.PROTECT,
        related_name="programs"
    )

    title = models.CharField(max_length=300)
    title_hi = models.CharField(max_length=300, blank=True)
    title_ur = models.CharField(max_length=300, blank=True)

    description = models.TextField()
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    duration = models.TextField(max_length=100 , blank=True, help_text="e.g. 3 month , 4 week")
    duration_hi = models.TextField(max_length=100 , blank=True)
    duration_ur = models.TextField(max_length=100 , blank=True)

    mode = models.CharField(max_length=100, blank=True, help_text="e.g. Online, Offline, Hybrid")
    mode_hi = models.CharField(max_length=100, blank=True)
    mode_ur = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to="women/programs/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ["title", "description", "duration", "mode"])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title



class ProgramVideo(models.Model):

    program = models.ForeignKey(
        WomenProgram,
        on_delete=models.CASCADE,
        related_name="videos"
    )

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True)
    title_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField(blank=True)

    video_url = models.URLField()

    source = models.CharField(
        max_length=100,
        blank=True,
        help_text="Example: YouTube, Government Channel"
    )

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ["title"])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class ProgramResource(models.Model):

    program = models.ForeignKey(
        WomenProgram,
        on_delete=models.CASCADE,
        related_name="resources"
    )

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200 , blank=True)
    title_ur = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)

    file = models.FileField(upload_to="women/resources/")

    resource_type = models.CharField(
        max_length=100,
        blank=True,
        help_text="Example: Guide, PDF, Training Material"
    )

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ["title"])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class SupportContact(models.Model):

    program = models.ForeignKey(
        WomenProgram,
        on_delete=models.CASCADE,
        related_name="support_contacts"
    )

    name = models.CharField(max_length=200)
    name_hi = models.CharField(max_length=200 , blank=True)
    name_ur = models.CharField(max_length=200, blank=True)

    phone = models.CharField(max_length=50)
    email = models.EmailField(blank=True)
    is_emergency_helpline = models.BooleanField(default=False, help_text="Check this to highlight the number in red as an emergency contact")

    address = models.TextField(blank=True)
    def save(self, *args, **kwargs):
        auto_translate_model_fields(self,["name"])
        super().save(*args,**kwargs)

    def __str__(self):
        return self.name


class SupportOrganization(models.Model):

    program = models.ForeignKey(
        WomenProgram,
        on_delete=models.CASCADE,
        related_name="organizations"
    )

    name = models.CharField(max_length=200)
    name_hi = models.CharField(max_length=200, blank=True)
    name_ur = models.CharField(max_length=200 , blank=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    website = models.URLField(blank=True)
    location = models.CharField(max_length=200, blank=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self,["name", "description"])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name




class GovernmentScheme(models.Model):

    program = models.ForeignKey(
        WomenProgram,
        on_delete=models.CASCADE,
        related_name="schemes"
    )

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True)
    title_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    eligibility = models.TextField(blank=True)
    eligibility_hi = models.TextField(blank=True)
    eligibility_ur = models.TextField(blank=True)

    benefits = models.TextField(blank=True)
    benefits_hi = models.TextField(blank=True)
    benefits_ur = models.TextField(blank=True)

    

    official_link = models.URLField()

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ["title", "description", "eligibility","benefits"])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class WomensEmpowermentFAQ(models.Model):

    program = models.ForeignKey(
        WomenProgram,
        on_delete=models.CASCADE,
        related_name="faqs"
    )

    question = models.CharField(max_length=300)
    question_hi = models.CharField(max_length=300, blank=True)
    question_ur = models.CharField(max_length=300, blank=True)
    
    answer = models.TextField()
    answer_hi = models.TextField(blank=True)
    answer_ur = models.TextField(blank=True)


    def save(self, *args,**kwargs):
        auto_translate_model_fields(self,["question", "answer"])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.question