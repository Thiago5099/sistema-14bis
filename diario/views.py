from django.shortcuts import render


def historico(request):
    # Procura o arquivo em diario/templates/diario/historico.html
    return render(request, 'diario/historico.html')