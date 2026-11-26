from django import forms

from .models import Anmeldung, Termin


class TerminForm(forms.ModelForm):
    class Meta:
        model = Termin
        fields = ["titel", "beschreibung", "datum", "ort", "max_teilnehmer"]
        widgets = {"datum": forms.DateTimeInput(attrs={"type": "datetime-local"})}


class AnmeldungForm(forms.ModelForm):
    class Meta:
        model = Anmeldung
        fields = ["hund"]

    def __init__(self, *args, user, **kwargs):
        super().__init__(*args, **kwargs)
        # nur eigene Hunde zur Auswahl
        self.fields["hund"].queryset = user.hunde.all()