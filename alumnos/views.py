from django.shortcuts import render
from django.http import HttpResponse

def index(requet):
    return HttpResponse("Hola mundo fabian hernandez")
# Create your views here.
