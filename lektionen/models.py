from django.conf import settings
from django.db import models


class Uebung(models.Model):
    SCHWIERIGKEITEN = [
        ("leicht", "Leicht"),
        ("mittel", "Mittel"),
        ("schwer", "Schwer"),
    ]

    trainer = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="uebungen"
    )
    titel = models.CharField(max_length=200)
    inhalt = models.TextField()
    schwierigkeit = models.CharField(max_length=20, choices=SCHWIERIGKEITEN, default="leicht")

    def __str__(self):
        return self.titel