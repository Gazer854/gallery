from django.db import models

# Create your models here.

class Photo(models.Model):
    title = models.CharField(max_length=200)
    image_url = models.URLField()
    photographer = models.CharField(max_length=200)
    likes = models.IntegerField(default=0)

    def __str__(self):
        return self.title