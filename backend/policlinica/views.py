from django.http import HttpResponse

def home(request):
    return HttpResponse("Bienvenido al sistema de gestión de laboratorio (clinica juan perez perez)")
