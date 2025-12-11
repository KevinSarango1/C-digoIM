#-*- coding: utf-8 -*-

from django.db import models

class Retroalimentación(models.Model):
    class Meta:
        pass

    id = models.IntegerField()
    fechaCreacion = models.DateField()
    descripcion = models.TextField()


