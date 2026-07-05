"""
Archivo: persona.py
Autor: Keilyn Acosta
Descripción: Clase abstracta Persona.
"""

from abc import ABC, abstractmethod


class Persona(ABC):

    def __init__(self, nombre, identificacion):
        self.nombre = nombre
        self.identificacion = identificacion

    @abstractmethod
    def mostrar_datos(self):
        pass