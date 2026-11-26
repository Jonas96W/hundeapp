from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    is_trainer = models.BooleanField(default=False)

class Hund(models.Model):
    besitzer = models.ForeignKey(
        User,
        on_delete= models.CASCADE,
        related_name="hunde"
    )
    name = models.CharField(max_length=100)
    rasse = models.CharField(max_length=100, blank=True)
    geburtsdatum = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name
