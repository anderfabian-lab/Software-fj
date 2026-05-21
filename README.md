# Sistema Integral Orientado a Objetos – Software FJ

## Descripción

Este trabajo consiste en el desarrollo de un sistema integral orientado a objetos para la empresa Software FJ, encargado de gestionar clientes, servicios y reservas, sin tener en cuenta bases de datos.

El sistema fue desarrollado en utilizando codigo en Python aplicando principios de Programación Orientada a Objetos, manejo avanzado de excepciones y registro de eventos mediante archivos de logs.


# Objetivos del Proyecto

- practicar la  Programación Orientada a Objetos.
- utilizar herencia, polimorfismo, abstracción y encapsulación.
- Implementacion y  manejo robusto de excepciones.
- Gestionar clientes, servicios y reservas.
- Registrar eventos y errores en archivos de logs.
- Mantener estabilidad del sistema ante cualquier error.



# Tecnologías Utilizadas

- Python 3
- Librería logging
- Programación Orientada a Objetos
- Manejo de excepciones


# Estructura del Proyecto

SoftwareFJ/
│
├── main.py
├── software_fj_logs.txt
└── README.md


# Características del Sistema

## Gestión de Clientes

El sistema permite:

- Registrar clientes.
- Validar nombres.
- Validar correos electrónicos.
- Validar teléfonos.



## Gestión de Servicios

El sistema maneja tres tipos de servicios:

### 1. Reserva de Salas

Permite reservar salas empresariales.

### 2. Alquiler de Equipos

Permite alquilar equipos tecnológicos.

### 3. Asesorías Especializadas

Permite solicitar consultorías especializadas.



# Programación Orientada a Objetos Aplicada

## Abstracción

Se implementaron clases abstractas:

- EntidadSistema
- Servicio



## Herencia

Las clases:

- ReservaSala
- AlquilerEquipo
- AsesoriaEspecializada

heredan de la clase Servicio.



## Polimorfismo

Cada servicio implementa su propio método:

```python
calcular_costo()