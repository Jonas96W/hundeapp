from django.urls import path

from . import views

app_name = "lektionen"

urlpatterns = [
    path("", views.uebung_liste, name="liste"),
    path("neu/", views.uebung_erstellen, name="erstellen"),
    path("<int:pk>/", views.uebung_detail, name="detail"),
]