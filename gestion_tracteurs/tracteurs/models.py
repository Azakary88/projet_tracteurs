# tracteurs/models.py
from django.db import models

class Tracteur(models.Model):
    nom = models.CharField(max_length=100)
    statut = models.CharField(max_length=20, default='disponible')  # disponible, en mission, en panne
