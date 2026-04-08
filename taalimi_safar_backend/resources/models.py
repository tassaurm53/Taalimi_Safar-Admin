from django.db import models

class Resource(models.Model):
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='resources/')
    is_login_required = models.BooleanField(default=True)
    download_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def increment_download(self):
        self.download_count += 1
        self.save()

    def __str__(self):
        return self.title