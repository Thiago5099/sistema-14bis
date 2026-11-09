"""Regras do app diario (aulas, presença, histórico, relatórios).

ATENÇÃO: as telas "Registrar Presença" e "Aula registrada" usam DADOS
MOCKADOS, baseados no protótipo do Figma (frame "Registrar Precença - 9").

Quando os models (Aula, AulaOferta, Presenca) e AlunoTurma estiverem
prontos, troque somente:
  - obter_aula_mock()      -> consulta real da Aula/Oferta
  - listar_alunos_mock()   -> alunos vinculados à turma (AlunoTurma)
  - registrar_presencas()  -> gravar com transaction.atomic()
As views e os templates não precisam mudar.
"""
from datetime import date

# ---------------------------------------------------------------------------
# Situações possíveis de presença (o Figma tem só Presente e Falta)
# ---------------------------------------------------------------------------
STATUS_PRESENTE = "presente"
STATUS_FALTA = "falta"

STATUS_CHOICES = (
    (STATUS_PRESENTE, "Presente"),
    (STATUS_FALTA, "Falta"),
)
STATUS_VALIDOS = {valor for valor, _ in STATUS_CHOICES}


# ---------------------------------------------------------------------------
# DADOS MOCKADOS (remover quando os models estiverem prontos)
# ---------------------------------------------------------------------------
# (id, matrícula, nome, situação inicial)
# A situação inicial existe só para a tela abrir igual ao Figma. Com dados
# reais, todos os alunos devem começar como "presente".
_ALUNOS_MOCK = [
    (1, "2024001", "João Pedro Silva", STATUS_PRESENTE),
    (2, "2024002", "Maria Eduarda Costa", STATUS_PRESENTE),
    (3, "2024003", "Lucas Almeida", STATUS_FALTA),
    (4, "2024004", "Ana Clara Ribeiro", STATUS_PRESENTE),
    (5, "2024005", "Gabriel Santos", STATUS_FALTA),
    (6, "2024006", "Beatriz Oliveira", STATUS_FALTA),
]


def obter_aula_mock():
    """Dados da aula que está sendo registrada (mock)."""
    return {
        "curso": "Piloto Privado (PPL)",
        "disciplina": "Navegação Aérea",
        "turma": "PPL-2024-1",
        "data": date.today(),
        "conteudo": (
            "Introdução à Navegação Aérea\n"
            "Conceitos básicos de cartas aeronáuticas e leitura de rota."
        ),
    }


def listar_alunos_mock():
    """Alunos da turma (mock)."""
    return [
        {
            "id": aluno_id,
            "matricula": matricula,
            "nome": nome,
            "status_inicial": status_inicial,
        }
        for aluno_id, matricula, nome, status_inicial in _ALUNOS_MOCK
    ]


# ---------------------------------------------------------------------------
# Regras da tela (valem também com dados reais)
# ---------------------------------------------------------------------------
def montar_linhas(alunos, dados=None):
    """Monta as linhas da tabela.

    `dados` é o request.POST (ou None no primeiro acesso). Valores de
    situação desconhecidos são descartados, então o que chega ao template
    é sempre um valor de STATUS_CHOICES ou vazio.
    """
    linhas = []
    for aluno in alunos:
        if dados is None:
            status = aluno.get("status_inicial", STATUS_PRESENTE)
        else:
            status = dados.get(f"status_{aluno['id']}", "")
            if status not in STATUS_VALIDOS:
                status = ""
        linhas.append({**aluno, "status": status, "erro": ""})
    return linhas


def validar_linhas(linhas):
    """Preenche linha['erro'] onde houver problema. Devolve True se tudo OK."""
    tudo_ok = True
    for linha in linhas:
        if not linha["status"]:
            linha["erro"] = "Selecione Presente ou Falta."
            tudo_ok = False
    return tudo_ok


def resumo(linhas):
    """Contagem usada na tela "Aula registrada"."""
    presentes = sum(1 for l in linhas if l["status"] == STATUS_PRESENTE)
    faltas = sum(1 for l in linhas if l["status"] == STATUS_FALTA)
    return {"total": len(linhas), "presentes": presentes, "faltas": faltas}


def registrar_presencas(aula, linhas):
    """Grava a presença da aula.

    TODO (quando os models existirem):

        from django.db import transaction

        with transaction.atomic():
            aula_obj = Aula.objects.create(...)
            Presenca.objects.bulk_create([
                Presenca(aula=aula_obj, aluno_id=l["id"], status=l["status"])
                for l in linhas
            ])
    """
    return None
