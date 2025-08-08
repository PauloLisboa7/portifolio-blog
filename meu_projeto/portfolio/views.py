from django.shortcuts import render
from django.http import HttpResponse


def sobre(request):
    return HttpResponse("Bem-vindo ao meu portfolio! Aqui você encontrará informações sobre mim e meus projetos.")
