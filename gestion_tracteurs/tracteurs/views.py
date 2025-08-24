# tracteurs/views.py
from rest_framework import viewsets
from .models import Tracteur
from .serializers import TracteurSerializer

class TracteurViewSet(viewsets.ModelViewSet):
    queryset = Tracteur.objects.all()
    serializer_class = TracteurSerializer
