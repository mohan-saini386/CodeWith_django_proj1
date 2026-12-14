from django.db import models

# Create your models here.

class Questions(models.Model):
    tittle = models.CharField(max_length=200)
    desc = models.CharField()   