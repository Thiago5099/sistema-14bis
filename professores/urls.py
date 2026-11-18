from django.urls import path

from . import views

app_name = "professores"

urlpatterns = [
    path("painel_professor/", views.painel_professor, name="painel-professor"),
]