# Proyecto Software FJ

## Autor
Keilyn Acosta

## Descripción

Este proyecto corresponde al desarrollo de una aplicación orientada a objetos en Python para la gestión de clientes, servicios y reservas.

El sistema implementa los principios de la Programación Orientada a Objetos (POO), incluyendo:

- Abstracción
- Herencia
- Encapsulamiento
- Polimorfismo

Además, incorpora el manejo de excepciones personalizadas y el registro de eventos y errores en un archivo de log (`errores.log`), garantizando la estabilidad del sistema ante fallos.

---

## Estructura del proyecto

- `persona.py`: Clase abstracta base Persona.
- `cliente.py`: Clase Cliente con validación de correo electrónico.
- `servicio.py`: Clase abstracta Servicio y sus derivadas.
- `reserva.py`: Gestión y procesamiento de reservas.
- `excepciones.py`: Excepciones personalizadas del sistema.
- `logger.py`: Registro de eventos y errores.
- `main.py`: Simulación de las 10 operaciones del sistema.
- `README.md`: Documentación del proyecto.

---

## Requisitos

- Python 3.10 o superior

---

## Ejecución

Ejecutar el programa principal:

```bash
python main.py