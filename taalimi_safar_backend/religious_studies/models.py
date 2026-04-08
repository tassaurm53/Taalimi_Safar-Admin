from django.db import models
from django.utils.text import slugify
from core.utils import auto_translate_model_fields


class Religion(models.Model):
    name = models.CharField(max_length=100)
    name_hi = models.CharField(max_length=100, blank=True)
    name_ur = models.CharField(max_length=100, blank=True)
    slug = models.SlugField(unique=True, blank=True, verbose_name="Web Link (Short URL)")

    def save(self, *args, **kwargs):
        # 👇 Smart Slug Generator (Handles duplicates gracefully)
        if not self.slug: 
            base_slug = slugify(self.name)
            new_slug = base_slug
            counter = 1
            while Religion.objects.filter(slug=new_slug).exists():
                new_slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = new_slug
            
        auto_translate_model_fields(self, ['name'])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
    
class ReligiousProgram(models.Model):
    religion = models.ForeignKey(Religion, on_delete=models.CASCADE, related_name="programs")
    program_name = models.CharField(max_length=255)
    program_name_hi = models.CharField(max_length=255, blank=True)
    program_name_ur = models.CharField(max_length=255, blank=True)
    
    slug = models.SlugField(unique=True, blank=True, verbose_name="Web Link (Short URL)")
    image = models.ImageField(upload_to="religious_programs/", blank=True, null=True)
    
    description = models.TextField()
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        # 👇 Smart Slug Generator (Handles duplicates gracefully)
        if not self.slug: 
            base_slug = slugify(self.program_name)
            new_slug = base_slug
            counter = 1
            while ReligiousProgram.objects.filter(slug=new_slug).exists():
                new_slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = new_slug
            
        auto_translate_model_fields(self, ['program_name', 'description'])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.program_name

class ReligiousProgramSection(models.Model):
    SECTION_TYPES = [
        ("overview", "Overview"), ("beliefs", "Beliefs"), ("scriptures", "Scriptures"),
        ("festivals", "Festivals"), ("rituals", "Practices & Rituals"),
        ("history", "History"), ("modern", "Modern Relevance"),
    ]
    program = models.ForeignKey(ReligiousProgram, on_delete=models.CASCADE, related_name="sections")
    section_type = models.CharField(max_length=30, choices=SECTION_TYPES)
    
    title = models.CharField(max_length=255)
    title_hi = models.CharField(max_length=255, blank=True)
    title_ur = models.CharField(max_length=255, blank=True)
    
    content = models.TextField()
    content_hi = models.TextField(blank=True)
    content_ur = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['title', 'content'])
        super().save(*args, **kwargs)

class ReligiousProgramVideo(models.Model):
    program = models.ForeignKey(ReligiousProgram, on_delete=models.CASCADE, related_name="videos")
    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True)
    title_ur = models.CharField(max_length=200, blank=True)
    youtube_link = models.URLField(help_text="Paste YouTube URL here")

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['title'])
        super().save(*args, **kwargs)

class ReligiousProgramReference(models.Model):
    program = models.ForeignKey(ReligiousProgram, on_delete=models.CASCADE, related_name="references")
    source_name = models.CharField(max_length=255, null=True, blank=True, help_text="E.g. Wikipedia, Official Site")
    reference_link = models.URLField()        

class ReligiousProgramFAQ(models.Model):
    program = models.ForeignKey(ReligiousProgram, on_delete=models.CASCADE, related_name="faqs")
    question = models.CharField(max_length=300)
    question_hi = models.CharField(max_length=300, blank=True)
    question_ur = models.CharField(max_length=300, blank=True)
    
    # Removed default="No answer provided."
    answer = models.TextField()
    answer_hi = models.TextField(blank=True)
    answer_ur = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['question', 'answer'])
        super().save(*args, **kwargs)