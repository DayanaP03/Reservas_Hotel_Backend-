from django.db import models
from reservas.models import Reserva

class Pago(models.Model):
    reserva = models.ForeignKey(Reserva, on_delete=models.CASCADE)

    monto = models.DecimalField(max_digits=10, decimal_places=2)
    metodo_pago = models.CharField(max_length=50)
    fecha_pago = models.DateField()


    def __str__(self):
        return f"Pago {self.id}"