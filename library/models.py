from django.db import models

class Book(models.Model):
    title=models.CharField(max_length=50)
    author=models.CharField(max_length=50)
    description=models.TextField()
    published_date=models.DateTimeField(auto_now_add=True)
    cover_image=models.ImageField()


# Create your models here.
