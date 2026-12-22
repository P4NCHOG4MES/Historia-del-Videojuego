# historia/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('pioneros/', views.pioneros, name='pioneros'),
    path('arcade/', views.arcade, name='arcade'),
    path('crisis-y-rescate/', views.crisis_rescate, name='crisis_rescate'),
    path('era-portatil/', views.portatil, name='portatil'),
    path('guerra-de-consolas/', views.guerra_consolas, name='guerra_consolas'),
    path('revolucion-3d/', views.revolucion_3d, name='revolucion_3d'),
    path('dominio-del-pc/', views.pc_gaming, name='pc_gaming'),
    path('era-conectada/', views.era_conectada, name='era_conectada'),
    path('era-moderna/', views.era_moderna, name='era_moderna'),
]