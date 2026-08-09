from django.shortcuts import render
from bot.services.chatbot import responder
from django.http import JsonResponse
# Create your views here.
from .models import Plato


def menu(request):
    
    entrantes = Plato.objects.filter(categoria='ENT')
    
    principales = Plato.objects.filter(categoria= 'PRI')
    
    postres = Plato.objects.filter(categoria = 'POS')
    
    bebidas = Plato.objects.filter(categoria = 'BEB')
    
    return render(request,'bot/carta.html', {'entrantes':entrantes, 'principales': principales, 'postres': postres, 'bebidas': bebidas})

def chat(request):

    mensaje = request.POST.get("mensaje")

    respuesta = responder(mensaje)

    return render(
        request,
        "bot/partials/mensaje_ia.html",
        {
            "respuesta": respuesta
        }
    )