from django.db import models
# models: traz as ferramentas para criar tabelas (models)
from django.conf import settings

# Cada classe que herda de models.Model vira uma TABELA no banco.
# Esta vira a tabela "usuarios_perfil" (nome do app + nome da classe).
# O Perfil guarda os dados extras de quem faz login no sistema.
class Perfil(models.Model):

    # Lista de opções para o campo "tipo".
    # Cada linha é: NOME_NO_CODIGO = 'valor salvo no banco', 'texto mostrado na tela'
    class Tipo(models.TextChoices):
        PROFESSOR = 'professor', 'Professor'
        ADMINISTRADOR = 'administrador', 'Administrador'

    # Liga o Perfil a UM usuário do Django (relação 1 para 1):
    # cada usuário tem no máximo um perfil, e cada perfil é de um só usuário.
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,

         # Se o usuário for apagado, o perfil dele é apagado junto.
        on_delete=models.CASCADE,
        related_name='perfil',
    )
    nome_completo = models.CharField(max_length=150)
    cpf = models.CharField(max_length=11, unique=True)
    tipo = models.CharField(max_length=15, choices=Tipo.choices)

    def __str__(self):
        return self.nome_completo
