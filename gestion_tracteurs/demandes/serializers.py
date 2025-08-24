from rest_framework import serializers
from .models import DemandeLabour

class DemandeLabourSerializer(serializers.ModelSerializer):
    class Meta:
        model = DemandeLabour
        fields = '__all__'
        read_only_fields = ['statut', 'agent_validation', 'gratuite', 'date_validation']
