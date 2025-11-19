from django.http import JsonResponse
from .models import UsuarioLaboratorista

def lista_laboratoristas(request):
    datos = list(UsuarioLaboratorista.objects.values())
    return JsonResponse(datos, safe=False)
