from django.contrib import admin

from .models import (
    AlunoCurso,
    AlunoDisciplina,
    AlunoTurma,
    Curso,
    CursoDisciplina,
    Disciplina,
    Oferta,
    Turma,
)


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("nome",)
    search_fields = ("nome",)


@admin.register(Disciplina)
class DisciplinaAdmin(admin.ModelAdmin):
    list_display = ("nome",)
    search_fields = ("nome",)


@admin.register(CursoDisciplina)
class CursoDisciplinaAdmin(admin.ModelAdmin):
    list_display = ("curso", "disciplina", "carga_horaria", "faltas_permitidas")
    list_filter = ("curso",)


@admin.register(Turma)
class TurmaAdmin(admin.ModelAdmin):
    list_display = ("nome", "curso", "disciplina", "periodo", "ano", "status")
    list_filter = ("status", "curso", "ano")
    search_fields = ("nome",)


@admin.register(AlunoCurso)
class AlunoCursoAdmin(admin.ModelAdmin):
    list_display = ("aluno", "curso", "status")
    list_filter = ("status", "curso")


@admin.register(AlunoTurma)
class AlunoTurmaAdmin(admin.ModelAdmin):
    list_display = ("aluno", "turma", "status")
    list_filter = ("status", "turma")


@admin.register(AlunoDisciplina)
class AlunoDisciplinaAdmin(admin.ModelAdmin):
    list_display = ("aluno", "curso", "disciplina", "status")
    list_filter = ("status", "curso")


@admin.register(Oferta)
class OfertaAdmin(admin.ModelAdmin):
    list_display = ("professor", "disciplina", "turma", "data_inicio")
    list_filter = ("turma",)