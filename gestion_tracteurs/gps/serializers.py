# gps/serializers.py
from rest_framework import serializers
from .models import TraceGPS

class TraceGPSSerializer(serializers.ModelSerializer):
    class Meta:
        model = TraceGPS
        fields = '__all__'