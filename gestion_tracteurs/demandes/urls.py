# --- urls.py (demandes/urls.py) ---
from django.urls import path
from .views import DemandeCreateView, ValiderDemandeView
from .views import mes_demandes_agriculteur, ajouter_demande


urlpatterns = [
    path('ajout/', DemandeCreateView.as_view(), name='ajout_demande'),
    path('valider/<int:pk>/', ValiderDemandeView.as_view(), name='valider_demande'),
    path('mes-demandes/', mes_demandes_agriculteur, name='mes_demandes_agriculteur'),
    path('ajouter-demande/', ajouter_demande, name='ajouter_demande'),
]


