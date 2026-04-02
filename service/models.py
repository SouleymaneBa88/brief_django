from django.db import models
from django.utils import timezone
# Create your models here.
class traiteurs(models.Model):
    nomComplet = models.CharField(max_length=100,verbose_name="Nom Complet")
    specialite = models.CharField(max_length=100,verbose_name='Specialite')
    description = models.TextField(verbose_name="Description")
    adress = models.CharField(max_length=100,verbose_name="Adresse")
    email = models.EmailField(verbose_name="Email")
    datedecreation = models.DateTimeField(auto_now_add=True,verbose_name="Date de creation")
    telephone = models.CharField(max_length=100,verbose_name="Telephone")
    image = models.URLField(max_length=300,blank=True,verbose_name="image")

    def __str__(self):
        return self.nomComplet