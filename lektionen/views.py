from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from termine.views import trainer_required

from .forms import UebungForm
from .models import Uebung


@login_required
def uebung_liste(request):
    return render(request, "lektionen/liste.html", {"uebungen": Uebung.objects.all()})


@login_required
def uebung_detail(request, pk):
    return render(request, "lektionen/detail.html", {"uebung": get_object_or_404(Uebung, pk=pk)})


@trainer_required
def uebung_erstellen(request):
    form = UebungForm(request.POST or None)
    if form.is_valid():
        uebung = form.save(commit=False)
        uebung.trainer = request.user
        uebung.save()
        messages.success(request, "Übung gespeichert.")
        return redirect("lektionen:detail", pk=uebung.pk)
    return render(request, "form.html", {"form": form, "titel": "Übung verfassen"})