from django.shortcuts import render

from django.http import HttpResponse

def accueil(request):
    return HttpResponse("<h1>Bienvenue dans le système de gestion des tracteurs 🚜</h1>")
