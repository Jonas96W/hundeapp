from django.conf import settings
from django.db import models

from accounts.models import Hund


class Termin(models.Model):
    trainer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="termine",
    )
    titel = models.CharField(max_length=200)
    beschreibung = models.TextField(blank=True)
    datum = models.DateTimeField()
    ort = models.CharField(max_length=200)
    max_teilnehmer = models.PositiveIntegerField(default=10)

    class Meta:
        ordering = ["datum"]

    def __str__(self):
        return f"{self.titel} ({self.datum:%d.%m.%Y})"

    def freie_plaetze(self):
        belegt = self.anmeldungen.filter(status=Anmeldung.ANGEMELDET).count()
        return self.max_teilnehmer - belegt

    def ist_voll(self):
        return self.freie_plaetze() <= 0


class Anmeldung(models.Model):
    ANGEMELDET = "angemeldet"
    STORNIERT = "storniert"
    STATUS_CHOICES = [(ANGEMELDET, "Angemeldet"), (STORNIERT, "Storniert")]

    termin = models.ForeignKey(
        Termin, on_delete=models.CASCADE, related_name="anmeldungen"
    )
    hund = models.ForeignKey(Hund, on_delete=models.CASCADE, related_name="anmeldungen")
    anmeldedatum = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=ANGEMELDET)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["termin", "hund"], name="eine_anmeldung_pro_hund"
            )
        ]

    def __str__(self):
        return f"{self.hund} -> {self.termin}"
