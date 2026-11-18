from django.contrib.auth.views import LoginView
from django.urls import path

from . import views

app_name = "usuarios"

urlpatterns = [
    path("login/", LoginView.as_view(template_name="usuarios/login.html"), name="login"),
    path("alterar-senha/", views.alterar_senha, name="alterar-senha"),
    path("esqueci-senha/", views.esqueci_senha, name="esqueci-senha"),
    path("painel_admin/", views.painel_admin, name="painel-admin"),
]