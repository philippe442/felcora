from django import forms
from .models import Space

class SpaceForm(forms.ModelForm):
    class Meta:
        model = Space
        fields = ['name']  # ← Retire 'description' si le champ n'existe pas
