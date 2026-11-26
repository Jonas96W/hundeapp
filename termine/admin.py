from django.contrib import admin

from .models import Anmeldung, Termin

admin.site.register(Termin)
admin.site.register(Anmeldung)