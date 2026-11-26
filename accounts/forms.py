from django import forms

from .models import Hund


class HundForm(forms.ModelForm):
    class Meta:
        model = Hund
        fields = ["name", "rasse", "geburtsdatum"]
        widgets = {"geburtsdatum": forms.DateInput(attrs={"type": "date"})}