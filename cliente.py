"""
Archivo: cliente.py
Autor: Keilyn Acosta
Descripción: Clase Cliente.
"""

from persona import Persona
from excepciones import ClienteInvalidoError


class Cliente(Persona):

    def __init__(self, nombre, identificacion, correo):
        super().__init__(nombre, identificacion)
        self.__correo = ""
        self.correo = correo  # usa el setter

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        # Validación directa (sin ValueError intermedio)
        if not valor or "@" not in valor:
            raise ClienteInvalidoError(
                "El correo del cliente no es válido."
            )

        self.__correo = valor

    def mostrar_datos(self):
        print("========== CLIENTE ==========")
        print(f"Nombre: {self.nombre}")
        print(f"Identificación: {self.identificacion}")
        print(f"Correo: {self.__correo}")
        print("=============================")