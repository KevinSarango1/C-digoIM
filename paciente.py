#-*- coding: utf-8 -*-

from django.db import models

class Paciente(models.Model):
    class Meta:
        pass

    id = models.IntegerField()
    nombre = models.TextField()
    email = models.TextField()
    cedula = models.IntegerField()
    sexo = models.TextField()
    altura = models.FloatField()
    peso = models.FloatField()
    fechaNacimiento = models.DateField()


