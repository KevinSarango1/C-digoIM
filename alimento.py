#-*- coding: utf-8 -*-

from django.db import models

class Alimento(models.Model):
    class Meta:
        pass

    id = models.IntegerField()
    nombre = models.TextField()
    categoria = models.TextField()
    caloriasPor100g = models.FloatField()
    grasasPor100g = models.FloatField()
    carbohidratosPor100g = models.FloatField()


