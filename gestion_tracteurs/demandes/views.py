# --- views.py (demandes/views.py) ---
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils import timezone
from .models import DemandeLabour
from .serializers import DemandeLabourSerializer

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import DemandeLabourForm
from .forms import DemandeForm
from demandes.models import Demande


class DemandeCreateView(generics.CreateAPIView):
    serializer_class = DemandeLabourSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ValiderDemandeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        try:
            demande = DemandeLabour.objects.get(pk=pk)
        except DemandeLabour.DoesNotExist:
            return Response({"error": "Demande non trouvée"}, status=status.HTTP_404_NOT_FOUND)

        if request.user.role != 'agent':
            return Response({"error": "Non autorisé"}, status=403)

        decision = request.data.get('statut')
        gratuite = request.data.get('gratuite')

        if decision not in ['acceptee', 'rejetee']:
            return Response({"error": "Statut invalide"}, status=400)

        demande.statut = decision
        demande.gratuite = gratuite if decision == 'acceptee' else None
        demande.agent_validation = request.user
        demande.date_validation = timezone.now()
        demande.save()

        return Response({"message": "Demande mise à jour"})

@login_required
def mes_demandes_agriculteur(request):
    demandes = Demande.objects.all()
    return render(request, 'demandes/mes_demandes.html', {'demandes': demandes})

def ajouter_demande(request):
    if request.method == 'POST':
        form = DemandeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mes_demandes_agriculteur')
    else:
        form = DemandeForm()
    return render(request, 'demandes/ajouter_demande.html', {'form': form})