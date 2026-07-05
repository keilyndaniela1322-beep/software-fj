"""
Archivo: servicio.py
Autor: Keilyn Acosta
Descripción: Clases de servicios.
"""

from abc import ABC, abstractmethod


class Servicio(ABC):

    def __init__(self, nombre, precio):

        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")

        self.nombre = nombre
        self.precio = precio

    @abstractmethod
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        pass

    @abstractmethod
    def descripcion(self):
        pass


class ReservaSala(Servicio):

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        subtotal = self.precio * duracion
        impuesto_valor = subtotal * impuesto
        return subtotal + impuesto_valor - descuento

    def descripcion(self):
        return "Reserva de sala para reuniones."


class AlquilerEquipo(Servicio):

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        subtotal = self.precio * duracion
        impuesto_valor = subtotal * impuesto
        return subtotal + impuesto_valor - descuento

    def descripcion(self):
        return "Alquiler de equipos tecnológicos."


class Asesoria(Servicio):

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        subtotal = self.precio * duracion
        impuesto_valor = subtotal * impuesto
        return subtotal + impuesto_valor - descuento

    def descripcion(self):
        return "Asesoría especializada."
    print("SERVICIO CARGADO CORRECTAMENTE")