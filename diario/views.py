from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import NoReverseMatch, reverse
from django.views.decorators.http import require_http_methods


def historico(request):
    # Procura o arquivo em diario/templates/diario/historico.html
    return render(request, 'diario/historico.html')
from . import services

# from django.contrib.auth.decorators import login_required
# Ative o @login_required nas views abaixo quando o login do app `usuarios`
# estiver configurado (LOGIN_URL no settings.py).

# Chave da sessão usada para levar a contagem até a tela "Aula registrada"
# enquanto os dados são mockados.
SESSAO_RESUMO = "diario_ultimo_registro_mock"


def _url_inicio():
    """Destino dos botões "Voltar" e "Voltar ao Início".

    Ajuste o nome da rota se o painel do professor tiver outro nome.
    """
    try:
        return reverse("professores:painel")
    except NoReverseMatch:
        return "/"


# @login_required
@require_http_methods(["GET", "POST"])
def registrar_presenca(request):
    """Tela Registrar presença dos alunos (dados mockados)."""
    aula = services.obter_aula_mock()
    alunos = services.listar_alunos_mock()

    if request.method == "POST":
        linhas = services.montar_linhas(alunos, request.POST)
        if services.validar_linhas(linhas):
            services.registrar_presencas(aula, linhas)
            contagem = services.resumo(linhas)
            request.session[SESSAO_RESUMO] = {
                "presentes": contagem["presentes"],
                "faltas": contagem["faltas"],
            }
            return redirect("diario:aula_registrada")
        messages.error(
            request,
            "Marque Presente ou Falta para todos os alunos antes de salvar.",
        )
    else:
        linhas = services.montar_linhas(alunos)

    contexto = {
        "linhas": linhas,
        "url_voltar": _url_inicio(),
    }
    return render(request, "diario/registrar_presenca.html", contexto)


# @login_required
@require_http_methods(["GET"])
def aula_registrada(request):
    """Tela "Aula registrada com sucesso!" (dados mockados)."""
    contagem = request.session.get(SESSAO_RESUMO)
    if not contagem:
        # Abriu a página direto, sem ter registrado nada.
        return redirect("diario:registrar_presenca")

    contexto = {
        "aula": services.obter_aula_mock(),
        "presentes": contagem["presentes"],
        "faltas": contagem["faltas"],
        "url_inicio": _url_inicio(),
    }
    return render(request, "diario/aula_registrada.html", contexto)


# @login_required
@require_http_methods(["GET"])
def registrar_aula(request):
    """Tela Registrar Aula (por enquanto só exibe o template)."""
    return render(request, "diario/registrar_aula.html")


# @login_required
@require_http_methods(["GET"])
def historico(request):
    """Tela Histórico de Aulas (por enquanto só exibe o template)."""
    return render(request, "diario/historico.html")