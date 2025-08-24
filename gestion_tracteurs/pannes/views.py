# pannes/views.py
from rest_framework import viewsets
from .models import Panne
from .serializers import PanneSerializer

class PanneViewSet(viewsets.ModelViewSet):
    queryset = Panne.objects.all()
    serializer_class = PanneSerializer

