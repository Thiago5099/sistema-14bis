from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.views.decorators.http import require_http_methods


@require_http_methods(["GET"])
def login(request):
    return render(request, "usuarios/login.html")


@require_http_methods(["GET"])
def esqueci_senha(request):
    return render(request, "usuarios/esqueci-senha.html")


@require_http_methods(["GET"])
def alterar_senha(request):
    return render(request, "usuarios/alterar-senha.html")


@login_required
@require_http_methods(["GET"])
def painel_admin(request):
    return render(request, "usuarios/painel_admin.html")