from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import HundForm


@login_required
def hund_hinzufuegen(request):
    form = HundForm(request.POST or None)
    if form.is_valid():
        hund = form.save(commit=False)
        hund.besitzer = request.user
        hund.save()
        messages.success(request, f"{hund.name} wurde hinzugefügt.")
        return redirect("core:dashboard")
    return render(request, "form.html", {"form": form, "titel": "Hund hinzufügen"})