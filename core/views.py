from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from termine.models import Anmeldung, Termin


@login_required
def dashboard(request):
    naechste = Termin.objects.filter(
        anmeldungen__hund__besitzer=request.user,
        anmeldungen__status=Anmeldung.ANGEMELDET,
        datum__gte=timezone.now(),
    ).distinct()[:5]
    context = {
        "naechste_termine": naechste,
        "hunde": request.user.hunde.all(),
    }
    return render(request, "core/dashboard.html", context)