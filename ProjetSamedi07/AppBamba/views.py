from django.shortcuts import render, redirect

from .models import Produit


# Create your views here.
def accueil(request):
    return render(request, 'AppBamba/accueil.html')


def liste(request):
    produits = Produit.objects.all()
    return render(request, 'AppBamba/liste.html', {'produits': produits})


def a_propros(request):
    return render(request, 'AppBamba/a_propos.html')


def addProduit(request):
    if request.method == "POST":
        libelle = request.POST.get('libelle')
        prix = request.POST.get('prix')
        quantite = request.POST.get('quantite')
        dateCreation = request.POST.get('dateCreation')
        
        if libelle and prix and quantite:
            Produit.objects.create(
                libelle=libelle,
                prix=prix,
                quantite=quantite,
                dateCreation=dateCreation if dateCreation else None
            )
    return redirect("liste")
