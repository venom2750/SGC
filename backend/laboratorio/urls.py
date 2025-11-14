from django.urls import path
from . import views

urlpatterns = [
   path('', views.lista_laboratoristas, name='lista_laboratoristas'),
]
