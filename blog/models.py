from django.db import models

# Create your models here.
class blog(models.Model):
  titre = models.CharField(max_length=150)
  desc = models.TextField(max_length=250)
  date = models.DateField(default='2024-01-01')


