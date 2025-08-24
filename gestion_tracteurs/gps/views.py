# gps/views.py
from rest_framework import viewsets
from .models import TraceGPS
from .serializers import TraceGPSSerializer

class TraceGPSViewSet(viewsets.ModelViewSet):
    queryset = TraceGPS.objects.all()
    serializer_class = TraceGPSSerializer
