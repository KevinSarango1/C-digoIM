#-*- coding: utf-8 -*-

from django.db import models

class Nutricionista(models.Model):
    class Meta:
        pass

    id = models.IntegerField()
    nombre = models.TextField()
    cedula = models.IntegerField()
    email = models.TextField()

