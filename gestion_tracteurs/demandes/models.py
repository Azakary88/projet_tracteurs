# damandes/models.py
from django.db import models
from users.models import User

class DemandeLabour(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('acceptee', 'Acceptée'),
        ('rejetee', 'Rejetée'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='demandes')
    superficie = models.FloatField()
    position = models.CharField(max_length=255)
    date_souhaitee = models.DateField()
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    agent_validation = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='validations')
    gratuite = models.BooleanField(null=True, blank=True)
    date_validation = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Demande par {self.user.username} ({self.superficie} ha)"

class Demande(models.Model):
    # Exemples de champs :
    titre = models.CharField(max_length=255)
    description = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre