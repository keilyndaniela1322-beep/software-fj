"""
Archivo: reserva.py
Autor: Keilyn Acosta
Descripción: Clase Reserva.
"""

from excepciones import ReservaError, ServicioNoDisponibleError
from logger import registrar_evento, registrar_error


class Reserva:

    def __init__(self, cliente, servicio, duracion):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):
        self.estado = "Confirmada"
        registrar_evento(f"Reserva confirmada para {self.cliente.nombre}")

    def cancelar(self):
        self.estado = "Cancelada"
        registrar_evento(f"Reserva cancelada para {self.cliente.nombre}")

    def procesar(self):

        try:

            if self.duracion <= 0:
                raise ReservaError("La duración debe ser mayor que cero.")

            if self.servicio is None:
                raise ServicioNoDisponibleError(
                    "Servicio no disponible."
                )

            costo = self.servicio.calcular_costo(
                self.duracion,
                impuesto=0.19
            )

        except Exception as e:
            registrar_error(str(e))
            raise

        else:
            self.confirmar()
            registrar_evento(
                f"Reserva realizada correctamente. Total: ${costo}"
            )
            return costo

        finally:
            registrar_evento("Finalizó el proceso de reserva.")