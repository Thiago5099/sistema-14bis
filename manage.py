#!/usr/bin/env python
# Linha para Linux e Mac: indica qual Python deve executar este arquivo.
# No Windows ela é ignorada.
"""Utilitário de linha de comando do Django para tarefas administrativas."""

# Importa duas bibliotecas que já vêm com o Python
import os   # permite mexer nas variáveis de ambiente do sistema
import sys  # permite ler o que foi digitado no terminal


def main():
    """Executa as tarefas administrativas."""

    # Diz ao Django onde está o arquivo de configurações (settings.py).
    # É por ele que o Django sabe qual banco usar e quais apps existem.
    # "setdefault" só define o valor se ele ainda não existir.
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sistema_14bis.settings')

    try:
        # Tenta importar a função que executa os comandos do Django
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Se o Django não for encontrado, mostra esta mensagem de erro.
        # O motivo mais comum é o venv não estar ativado.
        raise ImportError(
            "Não foi possível importar o Django. Você tem certeza de que ele "
            "está instalado e disponível na sua variável de ambiente "
            "PYTHONPATH? Você esqueceu de ativar um ambiente virtual?"
        ) from exc

    # Pega o que você digitou depois de "python" (por exemplo:
    # manage.py migrate) e manda o Django executar esse comando.
    # sys.argv é a lista com essas palavras digitadas.
    execute_from_command_line(sys.argv)


# Só executa o main() quando o arquivo é rodado diretamente
# (python manage.py ...). Se outro arquivo importasse o manage.py,
# o main() não rodaria sozinho.
if __name__ == '__main__':
    main()