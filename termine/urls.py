from django.urls import path

from . import views

app_name = "termine"

urlpatterns = [
    path("", views.termin_liste, name="liste"),
    path("neu/", views.termin_erstellen, name="erstellen"),
    path("<int:pk>/", views.termin_detail, name="detail"),
    path("<int:pk>/anmelden/", views.termin_anmelden, name="anmelden"),
]