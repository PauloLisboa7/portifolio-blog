from django.shortcuts import render

def sobre(request):
    return render(request, 'port/sobre.html', {
        'mensagem': 'Bem-vindo ao meu portfólio! Sou um desenvolvedor Django apaixonado por criar soluções web incríveis.'
    })
