from django.db import models

# Create your models here.
class student(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    document = models.FileField(upload_to='file/' )
    image=models.ImageField(upload_to='image/')

    passw= models.CharField(max_length=50)
    c_passw =models.CharField(max_length=50)