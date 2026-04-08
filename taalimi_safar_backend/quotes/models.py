from django.db import models
from deep_translator import GoogleTranslator
# Create your models here.

class Quote(models.Model):
    text = models.TextField(help_text="Education is the key to success.")
    author =models.CharField(max_length=100 ,help_text="Nelson Mandela")

    text_hi = models.TextField(blank=True, verbose_name="Quote(Hindi)")
    text_ur = models.TextField(blank=True, verbose_name="Quote(Urdu)")

    active = models.BooleanField(default= True, help_text="Uncheck to hide this quote from the app")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author} - {self.text[:30]}..."
    
    def save(self,*args, **kwargs):

        def safe_translate(text, target):
            try:
                return GoogleTranslator(source="auto" , target=target).translate(text)
            except:
                return text
            
        if self.text and not self.text_hi:
            self.text_hi = safe_translate(self.text, 'hi')

        if self.text and not self.text_ur:
            self.text_ur = safe_translate(self.text, 'ur')
    
        super(Quote, self).save(*args, **kwargs)