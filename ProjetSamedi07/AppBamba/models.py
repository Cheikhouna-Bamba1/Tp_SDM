from django.db import models


# Create your models here.
class Produit(models.Model):
    libelle = models.CharField(max_length=100)
    prix = models.DecimalField(max_digits=5, decimal_places=2)
    quantite = models.DecimalField(max_digits=5, decimal_places=2)
    dateCreation = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.libelle
