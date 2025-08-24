# demandes/forms.py
from django import forms
from .models import DemandeLabour

class DemandeLabourForm(forms.ModelForm):
    class Meta:
        model = DemandeLabour
        fields = ['superficie', 'position', 'date_souhaitee']
        widgets = {
            'date_souhaitee': forms.DateInput(attrs={'type': 'date'}),
            'position': forms.TextInput(attrs={'placeholder': 'Entrez la position'}),
        }

# demandes/forms.py
from django import forms
from .models import Demande  # Assurez-vous que le modèle Demande est défini

class DemandeForm(forms.ModelForm):
    class Meta:
        model = Demande
        fields = ['titre', 'description']  # adaptez les champs
