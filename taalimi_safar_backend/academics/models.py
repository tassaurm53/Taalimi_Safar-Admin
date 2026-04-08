from django.db import models
from deep_translator import GoogleTranslator



def quick_translate(text, target):
    if not text:
        return ""

    try:
        translator = GoogleTranslator(source='auto', target=target)
        return translator.translate(text)
    except Exception as e:
        print("Translation Error:", e)
        return text   # fallback to original text



# ----------------------------
# STREAM (Arts / Science etc)
# ----------------------------

class Stream(models.Model):

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='category_icons/', blank=True, null=True)

    name_hi = models.CharField(max_length=100, blank=True)
    name_ur = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):

        if self.name:
            self.name_hi = quick_translate(self.name, 'hi')
            self.name_ur = quick_translate(self.name, 'ur')

        super().save(*args, **kwargs)



# ----------------------------
# COURSE CATEGORY (UG / PG etc)
# ----------------------------

class CourseCategory(models.Model):

    name = models.CharField(max_length=150)

    description = models.TextField(blank=True)
    description_hi = models.TextField(blank=True)
    description_ur = models.TextField(blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):

        if self.description:
            self.description_hi = quick_translate(self.description, "hi")
            self.description_ur = quick_translate(self.description, "ur")

        super().save(*args, **kwargs)



# ----------------------------
# COURSE MODEL
# ----------------------------

class Course(models.Model):

    stream = models.ForeignKey(
        Stream,
        on_delete=models.CASCADE,
        related_name="courses"
    )

    course_type = models.ForeignKey(
        CourseCategory,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    # Mode Choices
    MODE_CHOICES = [
        ("full_time", "Full Time"),
        ("part_time", "Part Time"),
        ("online", "Online"),
        ("distance", "Distance"),
        ("hybrid", "Hybrid"),
    ]

    mode = models.CharField(
        max_length=20,
        choices=MODE_CHOICES,
        default="full_time"
    )

    # ---------- ENGLISH ----------
    course_name = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True)
    eligibility = models.TextField(blank=True)
    branches = models.TextField(blank=True)
    duration = models.CharField(max_length=100, blank=True)
    entrance_exam = models.TextField(blank=True)
    cutoff = models.CharField(max_length=100, blank=True)
    admission_process = models.TextField(blank=True)
    qualification = models.CharField(max_length=255, blank=True)
    average_salary = models.CharField(max_length=100, blank=True)
    future_scope = models.TextField(blank=True)

    documents_required = models.TextField(
        blank=True,
        null=True,
        help_text="List all required documents for admission"
    )

    # ---------- HINDI ----------
    course_name_hi = models.CharField(max_length=200, blank=True)
    description_hi = models.TextField(blank=True)
    eligibility_hi = models.TextField(blank=True)
    branches_hi = models.TextField(blank=True)

    # ---------- URDU ----------
    course_name_ur = models.CharField(max_length=200, blank=True)
    description_ur = models.TextField(blank=True)
    eligibility_ur = models.TextField(blank=True)
    branches_ur = models.TextField(blank=True)

    def __str__(self):
        return self.course_name if self.course_name else "Unnamed Course"

    def save(self, *args, **kwargs):

        if self.course_name:
            self.course_name_hi = quick_translate(self.course_name, "hi")
            self.course_name_ur = quick_translate(self.course_name, "ur")

        if self.description:
            self.description_hi = quick_translate(self.description, "hi")
            self.description_ur = quick_translate(self.description, "ur")

        if self.eligibility:
            self.eligibility_hi = quick_translate(self.eligibility, "hi")
            self.eligibility_ur = quick_translate(self.eligibility, "ur")

        if self.branches:
            self.branches_hi = quick_translate(self.branches, "hi")
            self.branches_ur = quick_translate(self.branches, "ur")

        super().save(*args, **kwargs)



# ----------------------------
# COURSE CURRICULUM
# ----------------------------

class CourseCurriculum(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="curriculum",
        null=True, 
        blank=True
    )

    title = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.title



# ----------------------------
# COLLEGE MODEL
# ----------------------------

class College(models.Model):

    COLLEGE_TYPE_CHOICES = [
        ("government", "Government"),
        ("private", "Private"),
        ("central_university", "Central University"),
        ("state_university", "State University"),
    ]

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="colleges",
        null=True,
        blank=True
    )

    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)

    college_type = models.CharField(
        max_length=20,
        choices=COLLEGE_TYPE_CHOICES,
        default="private",
        blank=True,
        null=True
    )

    admission = models.CharField(max_length=255, blank=True, null=True)
    college_fees = models.CharField(max_length=100, blank=True, null=True)
    website = models.URLField(blank=True)

    brochure = models.FileField(
        upload_to="college_brochures/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name
