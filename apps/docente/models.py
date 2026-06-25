from django.db import models

class Docente(models.Model):
    nombre = models.CharField(max_length=30)
    apellido = models.CharField(max_length=30)
    dni = models.IntegerField()
    email = models.CharField(max_length=40)
    
    def __str__(self):
        return f'{self.apellido} - {self.nombre}'