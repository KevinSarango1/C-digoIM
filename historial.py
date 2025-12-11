#-*- coding: utf-8 -*-

from django.db import models

class Historial(models.Model):
    class Meta:
        pass

    id = models.IntegerField()
    fecha = models.DateField()
    totalCaloriasConsumidas = models.FloatField()


