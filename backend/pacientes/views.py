from django.http import JsonResponse
from .models import Paciente

def lista_pacientes(request):
    datos = list(Paciente.objects.values())
    return JsonResponse(datos, safe=False)
