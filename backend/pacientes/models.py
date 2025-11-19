from django.db import models

# Create your models here.
class Cupo(models.Model):
    ESTADOS = [
        ('disponible', 'Disponible'),
        ('ocupado', 'Ocupado'),
    ]

    fecha = models.DateField()
    hora = models.TimeField()
    estado = models.CharField(max_length=15, choices=ESTADOS, default='disponible')

    def __str__(self):
        return f"{self.fecha} - {self.hora} ({self.estado})"


class Paciente(models.Model):
    nombre_completo = models.CharField(max_length=200)
    cedula = models.CharField(max_length=20, unique=True)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20, blank=True, null=True)
    tipo_examen = models.CharField(max_length=100)

    cupo_asignado = models.OneToOneField(
        Cupo,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre_completo} - {self.cedula}"
