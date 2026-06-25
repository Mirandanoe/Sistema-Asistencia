from django.db import models
from apps.docente.models import Docente

class Asistencia(models.Model):

    ESTADO_CHOICES = [
        ('P', 'Presente'),
        ('A', 'Ausente'),
    ]
    estado = models.CharField(max_length=1, choices=ESTADO_CHOICES)
    fecha = models.DateField()
    docente = models.ForeignKey(Docente, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.estado}'