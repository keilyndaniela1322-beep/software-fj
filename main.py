"""
Archivo: main.py
Autor: Keilyn Acosta
Descripción: Simulación de las 10 operaciones exigidas por la guía.
"""

from cliente import Cliente
from servicio import ReservaSala, AlquilerEquipo, Asesoria
from reserva import Reserva
from excepciones import ClienteInvalidoError, ServicioNoDisponibleError, ReservaError
from logger import registrar_evento, registrar_error

def ejecutar_simulaciones():
    print("=====================================================================")
    print("      INICIO DE SIMULACIÓN INTEGRAL CONTROLADA - SOFTWARE FJ         ")
    print("=====================================================================\n")
    registrar_evento("--- Inicialización del ciclo de pruebas simuladas ---")

    # Contenedores en memoria para la simulación
    banco_clientes = []
    banco_servicios = []
    banco_reservas = []

    # =====================================================================
    # OPERACIONES 1 A 4: GESTIÓN DE CLIENTES
    # =====================================================================
    print("--- Fase 1: Registro de Clientes ---")

    # Operación 1: Registro Exitoso de Cliente
    try:
        c1 = Cliente("Keilyn Acosta", "100200300", "keilyn@correo.com")
        banco_clientes.append(c1)
        print("Operación 1 [ÉXITO]: Cliente 1 creado con éxito.")
        c1.mostrar_datos()
    except ClienteInvalidoError as e:
        registrar_error(f"Error en Op 1: {e}")

    # Operación 2: Registro Fallido (Correo sin '@' activa tu try/except del setter)
    try:
        c2 = Cliente("Carlos Pérez", "400500600", "carlosperez_falso.com")
        banco_clientes.append(c2)
    except ClienteInvalidoError as e:
        registrar_error(f"Operación 2 [ERROR CONTROLADO]: {e}")
        print(f"Operación 2 [CONTROLADO]: Registro bloqueado. Razón: {e}")

    # Operación 3: Registro Exitoso de Cliente 2
    try:
        c3 = Cliente("Daniela Peña", "700800900", "daniela@correo.com")
        banco_clientes.append(c3)
        print("\nOperación 3 [ÉXITO]: Cliente 2 creado con éxito.")
        c3.mostrar_datos()
    except ClienteInvalidoError as e:
        registrar_error(f"Error en Op 3: {e}")

    # Operación 4: Registro Fallido 2 (Correo vacío para activar 'if not valor')
    try:
        c4 = Cliente("Juan Gómez", "111222333", "")
        banco_clientes.append(c4)
    except ClienteInvalidoError as e:
        registrar_error(f"Operación 4 [ERROR CONTROLADO]: {e}")
        print(f"Operación 4 [CONTROLADO]: Registro bloqueado. Razón: {e}")


    # =====================================================================
    # OPERACIONES 5 A 7: CONFIGURACIÓN DE SERVICIOS
    # =====================================================================
    print("\n--- Fase 2: Configuración de Servicios ---")

    # Operación 5: Creación Exitosa (Reserva de Sala)
    try:
        s1 = ReservaSala("Sala de Juntas Premium", 50.0)
        banco_servicios.append(s1)
        print(f"Operación 5 [ÉXITO]: Servicio '{s1.nombre}' configurado correctamente.")
    except ValueError as e:
        print(f"Error en Op 5: {e}")

    # Operación 6: Creación Fallida (Precio <= 0 activa el ValueError de tu clase Servicio)
    try:
        s2 = AlquilerEquipo("Computador Portátil", -15.0)
        banco_servicios.append(s2)
    except ValueError as e:
        print(f"Operación 6 [CONTROLADO]: Error de precio base detectado: '{e}'")

    # Operación 7: Creación Exitosa 2 (Asesoría)
    try:
        s3 = Asesoria("Asesoría Multimedia", 100.0)
        banco_servicios.append(s3)
        print(f"Operación 7 [ÉXITO]: Servicio '{s3.nombre}' configurado correctamente.")
    except ValueError as e:
        print(f"Error en Op 7: {e}")


    # =====================================================================
    # OPERACIONES 8 A 10: PROCESAMIENTO DE RESERVAS
    # =====================================================================
    print("\n--- Fase 3: Procesamiento de Reservas ---")

    # Operación 8: Procesamiento de Reserva Exitoso
    try:
        # Recibe: cliente, servicio, duracion
        r1 = Reserva(banco_clientes[0], banco_servicios[0], duracion=4)
        banco_reservas.append(r1)
        print("Iniciando proceso de Reserva 1:")
        costo_total = r1.procesar()
        print(f"Operación 8 [ÉXITO]: Reserva procesada. Costo con IVA: ${costo_total}")
    except Exception as e:
        print(f"Error inesperado en Op 8: {e}")

    # Operación 9: Reserva Fallida (Duración <= 0 activa tu 'raise ReservaError')
    try:
        r2 = Reserva(banco_clientes[1], banco_servicios[1], duracion=0)
        banco_reservas.append(r2)
        print("\nIniciando proceso de Reserva 2:")
        r2.procesar()
    except ReservaError as e:
        registrar_error(f"Operación 9 [ERROR CONTROLADO]: {e}")
        print(f"Operación 9 [CONTROLADO]: Flujo detenido de forma segura. Motivo: {e}")

    # Operación 10: Reserva Fallida (Servicio es None activa tu 'raise ServicioNoDisponibleError')
    try:
        r3 = Reserva(banco_clientes[0], None, duracion=5)
        print("\nIniciando proceso de Reserva 3:")
        r3.procesar()
    except ServicioNoDisponibleError as e:
        registrar_error(f"Operación 10 [ERROR CONTROLADO]: {e}")
        print(f"Operación 10 [CONTROLADO]: Flujo detenido de forma segura. Motivo: {e}")


    print("\n=====================================================================")
    print("    SIMULACIÓN CONCLUIDA CON ÉXITO: EL SISTEMA SE MANTUVO ESTABLE")
    print("=====================================================================")
    print("Revisa el archivo 'errores.log' para ver el reporte de auditoría.")

if __name__ == "__main__":
    ejecutar_simulaciones()