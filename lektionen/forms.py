from django import forms

from .models import Uebung


class UebungForm(forms.ModelForm):
    class Meta:
        model = Uebung
        fields = ["titel", "inhalt", "schwierigkeit"]