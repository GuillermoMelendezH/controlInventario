# recepcion/models.py
from django.db import models

class Recepcion(models.Model):
    EQUIPO_CHOICES = [
        ("Notebook", "Notebook"),
        ("Celular", "Celular"),
        ("Cpu", "Cpu"),
    ]
    ESTADO_CHOICES = [
        ("Ingresado", "Ingresado"),
        ("Diagnosticado", "Diagnosticado"),
        ("Reparado", "Reparado"),
        ("Sin arreglo", "Sin arreglo"),
        ("Entregado", "Entregado"),
    ]

    # Sugerencia: si quieres “fecha de creación” usa auto_now_add; si quieres “última actualización” usa auto_now.
    Fecha = models.DateTimeField(auto_now=True)

    Descripcion = models.CharField(max_length=500, blank=True)
    Precio = models.CharField(max_length=7)
    Anticipo = models.CharField(max_length=7)
    Nota = models.CharField(max_length=500, blank=True)

    Equipo = models.CharField(max_length=20, choices=EQUIPO_CHOICES, default="Cpu")
    Modelo = models.CharField(max_length=50, blank=True)
    Estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default="Ingresado")

    Entrega = models.CharField(max_length=500, blank=True)
    Liquidacion = models.CharField(max_length=7)

    class Meta:
        permissions = [
            ("ver_lista", "Ver Lista"),   # opcional; puedes usar los permisos por defecto
        ]

    def __str__(self):
        return f"{self.Equipo} - {self.Modelo} ({self.Estado})"


    
