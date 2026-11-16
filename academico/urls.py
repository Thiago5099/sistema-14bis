from django.urls import path

from . import views

app_name = "academico"

urlpatterns = [
    path("cadastrar-turma/", views.cadastrar_turma, name="cadastrar_turma"),
]