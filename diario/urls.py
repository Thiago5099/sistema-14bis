from django.urls import path

from . import views

app_name = "diario"

urlpatterns = [
    # Quando houver models: presenca/<int:aula_id>/
    path("presenca/", views.registrar_presenca, name="registrar_presenca"),
    path("aula-registrada/", views.aula_registrada, name="aula_registrada"),
    path("registrar-aula/", views.registrar_aula, name="registrar_aula"),
    path("historico/", views.historico, name="historico"),
]