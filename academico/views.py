from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.views.decorators.http import require_http_methods


@login_required
@require_http_methods(["GET"])
def cadastrar_turma(request):
    """Tela Cadastrar Turma (por enquanto só exibe o template)."""
    return render(request, "academico/cadastrar_turma.html")