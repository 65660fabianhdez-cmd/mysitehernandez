from django.shortcuts import render
from django.http import HttpResponse

def inicio(request):
    #return HttpResponse("Aplicacion de Materias Funciona Correctamente")
    return render(request, "materias/materias.html")
# Create your views here.
