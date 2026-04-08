from django.db import models
from django.utils.text import slugify
from core.utils import auto_translate_model_fields


class EducationBoard(models.Model):

    name = models.CharField(max_length=200)
    name_hi = models.CharField(max_length=200, blank=True)
    name_ur = models.CharField(max_length=200, blank=True)

   
    logo = models.ImageField(upload_to="boards/logos/", blank=True, null=True)

    website = models.URLField(blank=True)

    overview = models.TextField(blank=True)
    overview_hi = models.TextField(blank=True)
    overview_ur = models.TextField(blank=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):

        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1

            while EducationBoard.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        auto_translate_model_fields(self, [
            'name', 'overview', 'description'
        ])

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name



class BoardSubject(models.Model):

    board = models.ForeignKey(EducationBoard, on_delete=models.CASCADE, related_name="subjects")

    name = models.CharField(max_length=200)
    name_hi = models.CharField(max_length=200, blank=True)
    name_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['name', 'description'])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name



class ExamPattern(models.Model):

    board = models.ForeignKey(EducationBoard, on_delete=models.CASCADE, related_name="exam_patterns")

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True)
    title_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField()
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['title', 'description'])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title



class BoardNews(models.Model):

    board = models.ForeignKey(EducationBoard, on_delete=models.CASCADE, related_name="news")

    title = models.CharField(max_length=255)
    title_hi = models.CharField(max_length=255, blank=True)
    title_ur = models.CharField(max_length=255, blank=True)

    description = models.TextField()
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    date = models.DateField()
    link = models.URLField(blank=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['title', 'description'])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title



class SchoolProgram(models.Model):

    board = models.ForeignKey(EducationBoard, on_delete=models.CASCADE, related_name="programs")

    title = models.CharField(max_length=255)
    title_hi = models.CharField(max_length=255, blank=True)
    title_ur = models.CharField(max_length=255, blank=True)

    slug = models.SlugField(unique=True, blank=True)

    class_level = models.CharField(max_length=50)
    stream = models.CharField(max_length=50, blank=True)

    image = models.ImageField(upload_to="schools/images/", blank=True, null=True)

    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    overview = models.TextField(blank=True)
    overview_hi = models.TextField(blank=True)
    overview_ur = models.TextField(blank=True)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    duration = models.CharField(max_length=100, blank=True)
    duration_hi = models.CharField(max_length=100, blank=True)
    duration_ur = models.CharField(max_length=100, blank=True)

    eligibility = models.TextField(blank=True)
    eligibility_hi = models.TextField(blank=True)
    eligibility_ur = models.TextField(blank=True)

    exam_pattern = models.TextField(blank=True)
    exam_pattern_hi = models.TextField(blank=True)
    exam_pattern_ur = models.TextField(blank=True)

    def save(self, *args, **kwargs):

        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1

            while SchoolProgram.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        auto_translate_model_fields(self, [
            'title', 'overview', 'description',
            'duration', 'eligibility', 'exam_pattern'
        ])

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title



class SchoolPYQ(models.Model):

    program = models.ForeignKey(SchoolProgram, on_delete=models.CASCADE, related_name="pyqs")

    year = models.CharField(max_length=10)
    subject = models.CharField(max_length=100)

    exam_type = models.CharField(
        max_length=20,
        choices=[
            ("Board", "Board"),
            ("Sample", "Sample"),
            ("Model", "Model")
        ],
        blank=True
    )

    file = models.FileField(upload_to="schools/pyqs/")

    def __str__(self):
        return f"{self.subject} ({self.year})"



class LearningPlatform(models.Model):

    program = models.ForeignKey(SchoolProgram, on_delete=models.CASCADE, related_name="platforms")

    name = models.CharField(max_length=200)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    app_link = models.URLField(blank=True)
    website = models.URLField(blank=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['description'])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name



class SchoolResource(models.Model):

    program = models.ForeignKey(SchoolProgram, on_delete=models.CASCADE, related_name="resources")

    title = models.CharField(max_length=200)

    file = models.FileField(upload_to="schools/resources/")

    def __str__(self):
        return self.title


class SchoolFAQ(models.Model):

    program = models.ForeignKey(SchoolProgram, on_delete=models.CASCADE, related_name="faqs")

    question = models.TextField()
    question_hi = models.TextField(blank=True)
    question_ur = models.TextField(blank=True)

    answer = models.TextField()
    answer_hi = models.TextField(blank=True)
    answer_ur = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['question', 'answer'])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.question