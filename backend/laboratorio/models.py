from django.db import models

# Create your models here.
from django.contrib.auth.models import User

class UsuarioLaboratorista(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    rol = models.CharField(max_length=50, default='laboratorista')

    def __str__(self):
        return self.usuario.username
