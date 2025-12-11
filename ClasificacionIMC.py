#!/usr/bin/python
#-*- coding: utf-8 -*-

from enum import Enum

class ClasificacionIMC(Enum):
    BAJO_PESO = 1
    PESO_SALUDABLE = 2
    SOBREPESO = 3
    OBESIDAD = 4
