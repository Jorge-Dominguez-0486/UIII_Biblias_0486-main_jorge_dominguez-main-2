from django.db import models


# ==============================
#        MODELO CLIENTE
# ==============================
class ClienteGlobal(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20, null=True, blank=True)
    correo = models.EmailField(null=True, blank=True)
    direccion = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# ==============================
#         MODELO PEDIDO
# ==============================
class Pedido(models.Model):
    fecha_hora = models.DateTimeField(auto_now_add=True)
    total_neto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    metodo_pago = models.CharField(max_length=50)
    estado_pedido = models.CharField(max_length=50, default='Pendiente')
    impuesto_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    costo_envio = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    direccion_envio = models.CharField(max_length=255)

    # Relación 1-N con ClienteGlobal
    cliente = models.ForeignKey(
        ClienteGlobal,
        on_delete=models.CASCADE,
        related_name="pedidos"
    )

    def __str__(self):
        return f"Pedido #{self.pk} - Cliente: {self.cliente.apellido}"
