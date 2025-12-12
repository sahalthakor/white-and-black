from django.db import models

class Picture(models.Model):
    title = models.CharField(max_length=200, blank=True)
    original = models.ImageField(upload_to='originals/')
    bw_image = models.ImageField(upload_to='bw/', null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or f"Picture {self.pk}"
