from django.contrib import admin

from .models import Perfil


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ("nome_completo", "cpf", "tipo", "usuario")
    list_filter = ("tipo",)
    search_fields = ("nome_completo", "cpf")