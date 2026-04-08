from django.db import models
from django.utils.text import slugify
from core.utils import auto_translate_model_fields


class ImportantCategory(models.Model):

    name = models.CharField(max_length=200)
    name_hi = models.CharField(max_length=200, blank=True)
    name_ur = models.CharField(max_length=200, blank=True)

    link = models.SlugField(unique=True, blank=True)

    icon = models.ImageField(upload_to="important_dates/icons/", blank=True, null=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self,*args,**kwargs):

        if not self.link:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1

            while ImportantCategory.objects.filter(link=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.link = slug

        auto_translate_model_fields(self,['name','description'])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.name


class ImportantProgram(models.Model):

    category = models.ForeignKey(
        ImportantCategory,
        on_delete=models.CASCADE,
        related_name="programs"
    )

    title = models.CharField(max_length=255)
    title_hi = models.CharField(max_length=255, blank=True)
    title_ur = models.CharField(max_length=255, blank=True)

    link = models.SlugField(unique=True, blank=True)

    image = models.ImageField(upload_to="important_dates/images/", blank=True)

    is_featured = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    overview = models.TextField(blank=True)
    overview_hi = models.TextField(blank=True)
    overview_ur = models.TextField(blank=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    eligibility = models.TextField(blank=True)
    eligibility_hi = models.TextField(blank=True)
    eligibility_ur = models.TextField(blank=True)

    age_limit = models.CharField(max_length=100, blank=True)
    
    application_fee = models.CharField(max_length=100, blank=True)

    selection_process = models.TextField(blank=True)
    selection_process_hi = models.TextField(blank=True)
    selection_process_ur = models.TextField(blank=True)

    official_notification = models.URLField(blank=True)

    def save(self,*args,**kwargs):

        if not self.link:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1

            while ImportantProgram.objects.filter(link=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.link = slug

        auto_translate_model_fields(self,[
            'title',
            'overview',
            'description',
            'eligibility',
            'selection_process',
            'age_limit',
            'application_fee'
        ])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.title


class OfficialWebsite(models.Model):

    program = models.ForeignKey(ImportantProgram,on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    website_link = models.URLField()

    def __str__(self):
        return self.title



class ImportantDate(models.Model):

    program = models.ForeignKey(
        ImportantProgram,
        on_delete=models.CASCADE,
        related_name="important_dates"
    )

    title = models.CharField(max_length=200)

    date = models.DateField()

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)


    def __str__(self):
        return self.title


class ApplicationStep(models.Model):

    program = models.ForeignKey(
        ImportantProgram,
        on_delete=models.CASCADE,
        related_name="application_steps"
    )

    step_number = models.IntegerField()

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True)
    title_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField()
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    def save(self,*args,**kwargs):

        auto_translate_model_fields(self,['title','description'])

        super().save(*args,**kwargs)

    def __str__(self):
        return f"{self.step_number}. {self.title}"


class RequiredDocument(models.Model):

    program = models.ForeignKey(ImportantProgram,on_delete=models.CASCADE)

    name = models.CharField(max_length=200)
    name_hi = models.CharField(max_length=200, blank=True)
    name_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    def save(self,*args,**kwargs):

        auto_translate_model_fields(self,['name','description'])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.name



class ExamStage(models.Model):

    program = models.ForeignKey(
        ImportantProgram,
        on_delete=models.CASCADE,
        related_name="exam_stages"
    )

    name = models.CharField(max_length=200)
    name_hi = models.CharField(max_length=200, blank=True)
    name_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    def save(self,*args,**kwargs):

        auto_translate_model_fields(self,['name','description'])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.name


class ExamPattern(models.Model):

    program = models.ForeignKey(
        ImportantProgram,
        on_delete=models.CASCADE,
        related_name="exam_patterns"
    )

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True)
    title_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    def save(self,*args,**kwargs):

        auto_translate_model_fields(self,['title','description'])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.title


class ProgramSyllabus(models.Model):

    program = models.ForeignKey(
        ImportantProgram,
        on_delete=models.CASCADE,
        related_name="program_syllabus"
    )

    subject = models.CharField(max_length=200)
    subject_hi = models.CharField(max_length=200, blank=True)
    subject_ur = models.CharField(max_length=200, blank=True)

    topics = models.TextField()
    topics_hi = models.TextField(blank=True)
    topics_ur = models.TextField(blank=True)

    def save(self,*args,**kwargs):

        auto_translate_model_fields(self,['subject','topics'])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.subject


class PreparationStrategy(models.Model):

    program = models.ForeignKey(
        ImportantProgram,
        on_delete=models.CASCADE,
        related_name="preparation_strategies"
    )

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True)
    title_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField()
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    video_link = models.URLField(blank=True)

    website_link = models.URLField(blank=True)

    def save(self,*args,**kwargs):

        auto_translate_model_fields(self,['title','description'])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.title


class PreviousYearPaper(models.Model):

    program = models.ForeignKey(
        ImportantProgram,
        on_delete=models.CASCADE
    )

    year = models.IntegerField()

    paper_file = models.FileField(upload_to="important_dates/papers/")

    description = models.CharField(max_length=200, blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    def __str__(self):
        return f"{self.program.title} - {self.year}"


class Cutoff(models.Model):

    program = models.ForeignKey(
        ImportantProgram,
        on_delete=models.CASCADE
    )

    year = models.IntegerField()

    category = models.CharField(max_length=100)

    cutoff_marks = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.program.title} {self.year}"


class AttemptLimit(models.Model):

    program = models.ForeignKey(
        ImportantProgram,
        on_delete=models.CASCADE
    )

    category = models.CharField(max_length=100)

    max_attempts = models.IntegerField()

    def __str__(self):
        return f"{self.category} - {self.max_attempts}"


class ReservationBenefit(models.Model):

    program = models.ForeignKey(
        ImportantProgram,
        on_delete=models.CASCADE
    )

    category = models.CharField(max_length=100)

    age_relaxation = models.CharField(max_length=100)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    def __str__(self):
        return self.category
    

class ImportantDateFAQ(models.Model):

    program = models.ForeignKey(ImportantProgram,on_delete=models.CASCADE)

    question = models.TextField()
    question_hi = models.TextField(blank=True)
    question_ur = models.TextField(blank=True)

    answer = models.TextField()
    answer_hi = models.TextField(blank=True)
    answer_ur = models.TextField(blank=True)

    def save(self,*args,**kwargs):

        auto_translate_model_fields(self,['question','answer'])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.question
