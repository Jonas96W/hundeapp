from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AnmeldungForm, TerminForm
from .models import Anmeldung, Termin


def trainer_required(view):
    @login_required
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_trainer:
            raise PermissionDenied
        return view(request, *args, **kwargs)
    return wrapper


@login_required
def termin_liste(request):
    return render(request, "termine/liste.html", {"termine": Termin.objects.all()})


@login_required
def termin_detail(request, pk):
    termin = get_object_or_404(Termin, pk=pk)
    return render(request, "termine/detail.html", {"termin": termin})


@trainer_required
def termin_erstellen(request):
    form = TerminForm(request.POST or None)
    if form.is_valid():
        termin = form.save(commit=False)
        termin.trainer = request.user
        termin.save()
        messages.success(request, "Termin erstellt.")
        return redirect("termine:detail", pk=termin.pk)
    return render(request, "form.html", {"form": form, "titel": "Termin erstellen"})


@login_required
def termin_anmelden(request, pk):
    termin = get_object_or_404(Termin, pk=pk)
    if request.user.is_trainer:
        raise PermissionDenied
    if termin.ist_voll():
        messages.error(request, "Dieser Termin ist leider voll.")
        return redirect("termine:detail", pk=pk)

    form = AnmeldungForm(request.POST or None, user=request.user)
    if form.is_valid():
        hund = form.cleaned_data["hund"]
        _, neu = Anmeldung.objects.get_or_create(termin=termin, hund=hund)
        if neu:
            messages.success(request, f"{hund.name} ist angemeldet.")
        else:
            messages.warning(request, f"{hund.name} ist schon angemeldet.")
        return redirect("termine:detail", pk=pk)
    return render(request, "form.html", {"form": form, "titel": f"Anmelden: {termin.titel}"})