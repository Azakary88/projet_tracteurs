# base/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models
from users.models import User, ROLES


class Tracteur(models.Model):
    nom = models.CharField(max_length=100)
    etat = models.CharField(max_length=20, choices=[
        ('disponible', 'Disponible'),
        ('en_mission', 'En mission'),
        ('en_panne', 'En panne'),
        ('maintenance', 'Maintenance'),
    ])
    localisation_actuelle = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.nom} - {self.etat}"


class DemandeLabour(models.Model):
    ETAT_CHOICES = [
        ('en_attente', 'En attente'),
        ('validee', 'Validée'),
        ('rejetee', 'Rejetée'),
    ]
    producteur = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'agriculteur'}, related_name='demandes_base')
    superficie = models.FloatField()
    localisation = models.CharField(max_length=255)
    date_souhaitee = models.DateField()
    est_gratuit = models.BooleanField(default=False)
    niveau_validation = models.CharField(max_length=20, choices=ROLES, blank=True, null=True)
    etat = models.CharField(max_length=20, choices=ETAT_CHOICES, default='en_attente')
    tracteur = models.ForeignKey(Tracteur, on_delete=models.SET_NULL, null=True, blank=True)
    superficie_labouree = models.FloatField(default=0)

    def __str__(self):
        return f"Demande par {self.producteur} - {self.superficie} ha"


class Panne(models.Model):
    tracteur = models.ForeignKey(Tracteur, on_delete=models.CASCADE)
    description = models.TextField()
    date_panne = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Panne sur {self.tracteur.nom} - {self.date_panne}"


class TraceGPS(models.Model):
    tracteur = models.ForeignKey(Tracteur, on_delete=models.CASCADE)
    latitude = models.FloatField()
    longitude = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tracteur.nom} - {self.latitude}, {self.longitude}"
