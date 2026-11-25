from django.contrib import admin

from .models import Aula, Presenca


class PresencaInline(admin.TabularInline):
    """Presenças dentro da tela da Aula, uma linha por aluno."""

    model = Presenca
    extra = 3


@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = ("data", "conteudo", "criado_em")
    list_filter = ("data",)
    filter_horizontal = ("ofertas",)
    inlines = [PresencaInline]


@admin.register(Presenca)
class PresencaAdmin(admin.ModelAdmin):
    list_display = ("aula", "aluno", "presente")
    list_filter = ("presente", "aula")