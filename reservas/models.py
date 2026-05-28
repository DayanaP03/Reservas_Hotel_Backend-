from django.db import models
from clientes.models import Cliente
from habitaciones.models import Habitacion

class Reserva(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    habitacion = models.ForeignKey(Habitacion, on_delete=models.CASCADE)

    fecha_entrada = models.DateField()
    fecha_salida = models.DateField()

    estado = models.CharField(max_length=30)

    def __str__(self):
        return f"Reserva {self.id}"