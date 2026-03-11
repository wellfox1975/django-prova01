from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
   # return HttpResponse('<h1>SindApp</h1><p>Bem Vindo ao Portal do Associado!</p>')
   return render(request,'associado/index.html')

def perfil(request):
   # return HttpResponse('<h1>SindApp</h1><p>Bem Vindo ao Portal do Associado!</p>')
   return render(request,'associado/perfil.html')
