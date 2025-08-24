# pannes/models.py
from django.db import models
from tracteurs.models import Tracteur

class Panne(models.Model):
    tracteur = models.ForeignKey(Tracteur, on_delete=models.CASCADE)
    description = models.TextField()
    date_signalement = models.DateTimeField(auto_now_add=True)