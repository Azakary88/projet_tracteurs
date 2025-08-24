# gps/models.py
from django.db import models
from demandes.models import DemandeLabour

class TraceGPS(models.Model):
    demande = models.ForeignKey('demandes.DemandeLabour', on_delete=models.CASCADE)
    latitude = models.FloatField()
    longitude = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)