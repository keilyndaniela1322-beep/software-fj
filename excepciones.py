"""
Archivo: excepciones.py
Autor: Keilyn Acosta
Descripción: Excepciones personalizadas.
"""


class ClienteInvalidoError(Exception):
    pass


class ServicioNoDisponibleError(Exception):
    pass


class ReservaError(Exception):
    pass