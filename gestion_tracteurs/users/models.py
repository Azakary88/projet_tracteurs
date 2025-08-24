# users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

# Déplacer ici pour pouvoir l'importer ailleurs
ROLES = [
    ('admin', 'Admin'),
    ('agent', 'Agent Agricole'),
    ('farmer', 'Agriculteur'),
]

class User(AbstractUser):
    role = models.CharField(max_length=10, choices=ROLES, default='farmer')

    def __str__(self):
        return f"{self.username} ({self.role})"
