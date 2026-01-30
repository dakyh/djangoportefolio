from django.db import models
# Create your models here.
class portefolioApp(models.Model):
  titre = models.CharField(max_length=150)
  desc = models.TextField(max_length=250)
  img = models.ImageField(upload_to='portefolioApp/img')
  url= models.URLField(blank=True) #blank pour peut => (avoir ou pas de valeur)
  

    

