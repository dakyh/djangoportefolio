from django.shortcuts import render
from .models import portefolioApp

# Create your views here.
def affichePortefolioApp (request):
  portefolioApps = portefolioApp.objects.all()
  return render (request,'portefolio/portefolio.html',{'portefolioApps':portefolioApps})