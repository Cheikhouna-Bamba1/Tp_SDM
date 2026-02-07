from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('accueil.html', views.accueil),
    path('liste/', views.liste, name='liste'),
    path('a-propos/', views.a_propros, name='a-propos'),
    path('add-produit/', views.addProduit, name='add-produit'),
]
