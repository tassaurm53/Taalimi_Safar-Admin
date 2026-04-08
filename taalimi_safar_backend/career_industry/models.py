from django.db import models
from django.utils.text import slugify
from core.utils import auto_translate_model_fields


class IndustryCategory(models.Model):

    name = models.CharField(max_length=200)
    name_hi = models.CharField(max_length=200, blank=True)
    name_ur = models.CharField(max_length=200, blank=True)

    link = models.SlugField(unique=True, blank=True)

    icon = models.ImageField(upload_to="industries/icons/", blank=True, null=True)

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

            while IndustryCategory.objects.filter(link=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.link = slug

        auto_translate_model_fields(self,['name','description'])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.name


class IndustryProgram(models.Model):

    category = models.ForeignKey(
        IndustryCategory,
        on_delete=models.CASCADE,
        related_name="programs"
    )

    title = models.CharField(max_length=255)
    title_hi = models.CharField(max_length=255, blank=True)
    title_ur = models.CharField(max_length=255, blank=True)

    link = models.SlugField(unique=True, blank=True)

    demand_level = models.CharField(
        max_length=50,
        choices=[
            ("High","High"),
            ("Medium","Medium"),
            ("Low","Low")
        ],
        blank=True
    )

    image = models.ImageField(upload_to="industries/images/", blank=True, null = True)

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

    future_scope = models.TextField(blank=True)
    future_scope_hi = models.TextField(blank=True)
    future_scope_ur = models.TextField(blank=True)

    average_salary = models.CharField(max_length=100, blank=True)
    average_salary_hi = models.CharField(max_length=100, blank=True)
    average_salary_ur = models.CharField(max_length=100, blank=True)


    def save(self,*args,**kwargs):

        if not self.link:
            self.link = slugify(self.title)

        auto_translate_model_fields(self,[
            'title',
            'overview',
            'description',
            'duration',
            'eligibility',
            'future_scope',
            'average_salary'
        ])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.title


class CareerPath(models.Model):

    program = models.ForeignKey(
        IndustryProgram,
        on_delete=models.CASCADE,
        related_name="career_paths"
    )

    title = models.CharField(max_length=200)
    title_hi = models.CharField(max_length=200, blank=True)
    title_ur = models.CharField(max_length=200, blank=True)

    description = models.TextField()
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    salary_range = models.CharField(max_length=100, blank=True)

    def save(self,*args,**kwargs):

        auto_translate_model_fields(self,['title','description'])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.title

class CareerRoadmap(models.Model):

    program = models.ForeignKey(
        IndustryProgram,
        on_delete=models.CASCADE,
        related_name="roadmaps"
    )

    step_number = models.IntegerField()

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
        return f"{self.step_number}. {self.title}"


class Skill(models.Model):

    program = models.ForeignKey(IndustryProgram,on_delete=models.CASCADE)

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


class Tool(models.Model):

    program = models.ForeignKey(IndustryProgram,on_delete=models.CASCADE)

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


class LearningPlatform(models.Model):

    program = models.ForeignKey(IndustryProgram,on_delete=models.CASCADE)

    name = models.CharField(max_length=200)

    

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)
    video_link = models.URLField(blank=True)

    website = models.URLField(blank=True)

    def save(self,*args,**kwargs):

        auto_translate_model_fields(self,['description'])

        super().save(*args,**kwargs)

    def __str__(self):
        return self.name


class HiringCity(models.Model):

    program = models.ForeignKey(IndustryProgram,on_delete=models.CASCADE)

    city = models.CharField(max_length=200)

    country = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.city


class ProgramResource(models.Model):

    program = models.ForeignKey(IndustryProgram,on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    file = models.FileField(upload_to="industries/resources/")

    def __str__(self):
        return self.title


class  IndustryProgramFAQ(models.Model):

    program = models.ForeignKey(IndustryProgram, on_delete=models.CASCADE)

    question = models.TextField()
    question_hi = models.TextField(blank=True)
    question_ur = models.TextField(blank=True)

    answer = models.TextField()
    answer_hi = models.TextField(blank=True)
    answer_ur = models.TextField(blank=True)

    def save(self, *args, **kwargs):

        auto_translate_model_fields(self, [
            'question',
            'answer'
        ])

        super().save(*args, **kwargs)

    def __str__(self):
        return self.question
