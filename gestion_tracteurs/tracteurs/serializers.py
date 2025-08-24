from rest_framework import serializers
from .models import Tracteur

class TracteurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tracteur
        fields = '__all__'
