from abc import ABC, abstractmethod        # crear clases abstactas.        
from datetime import datetime              # Manejo de fechas
import logging                             # Registro de eventos y errores


logging.basicConfig(                       # Llama al método basicConfig() de la librería logging
    filename="software_fj_logs.txt",       # Nombre del archivo donde se guardarán los logs.
    level=logging.INFO,                    # Nivel minimo  de msn que s evan a guardar
    format="%(asctime)s - %(levelname)s - %(message)s"     # Define visualizacion de cada archivo

    )


# Personalizar excepciones #

class ClienteError(Exception):                   # Crear clase "problema con clientes" basado en exception
    pass

class ServicioError(Exception):                  # Excepcion para errores relacionados con servicios
    pass

class ReservaError(Exception):                  # Excepcion para problemas con reservas 
    pass


#clase abstacta principal#

class EntidadSistema(ABC):                      

    def __init__(self, identificador):         # constructor que reciba el identificador 
        self._identificador = identificador    # almacena identificador dentro del objeto

    @abstractmethod                            # obliga a tener la misma estructura para las clases hijas
    def mostrar_info(self):                    # Polimorfismo, mismo metodo de formas diferentes
        pass



class Cliente(EntidadSistema):                  # clientes del sistema

    def __init__(self, identificador, nombre, correo, telefono):          # constructor para clientes con Nombre, correo y telefono.
        super().__init__(identificador)

        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono


# encapsulación
class Persona:
     def _init_(self, nombre, correo, telefono):
          self.__nombre = nombre
          self.__correo = correo
          self.__telefono = telefono

# metodo para visualizar datos
def mostrar_datos(self):
     print(f"Nombre: {self.__nombre}")
     print(f"Correo: {self.__correo}")
     print(f"Teléfono: {self.__telefono}")

# metodo para actualziar datos
def actualizar_datos(self, nombre=None, correo=None, telefono=None):

     if nombre:
         self.__nombre = nombre

     if correo:
         self.__correo = correo
    
     if telefono:
         self.__telefono = telefono

# clase abstracta para servicio

class Servicio(ABC):

    def __init__(self, nombre, tarifa_base):
        self.nombre = nombre
        self.tarifa_base = tarifa_base

    @abstractmethod
    def calcular_costo(self, horas):
        pass


# servicios especializados

# Reservar sala

class ReservaSala(Servicio):

    def __init__(self, nombre, tarifa_base, capacidad):
        super().__init__(nombre, tarifa_base)
        self.capacidad = capacidad

# Clase base
class Servicio:
    def __init__(self, nombre, tarifa_base):
        self.nombre = nombre
        self.tarifa_base = tarifa_base

    def calcular_costo(self, horas):
        return self.tarifa_base * horas


# Alquilar equipo
class AlquilerEquipo(Servicio):

    def __init__(self, nombre, tarifa_base, tipo_equipo):
        super().__init__(nombre, tarifa_base)
        self.tipo_equipo = tipo_equipo


# Asesoría especializada
class AsesoriaEspecializada(Servicio):

    def __init__(self, nombre, tarifa_base, especialidad):
        super().__init__(nombre, tarifa_base)
        self.especialidad = especialidad


# Excepción personalizada
class ServicioError(Exception):
    pass


# Validaciones
def calcular():
    horas = 8

    if horas <= 0:
        raise ServicioError("Horas inválidas")

    servicio = AlquilerEquipo("Portatil", 100, "computo")
    costo = servicio.calcular_costo(horas)

    print(f"Costo total: {costo}")


# Crear clase Reserva
class Reserva:

    def __init__(self, cliente, servicio, horas):
        self.cliente = cliente
        self.servicio = servicio
        self.horas = horas
        self.estado = "Pendiente"

    # métodos de reserva
    def confirmar(self):
        self.estado = "Confirmada"

    def cancelar(self):
        self.estado = "Cancelada"

    # Método sobrecargado (simulado con parámetros)
    def procesar_pago(self, impuesto=0.19, descuento=0):
        total = self.servicio.tarifa_base * self.horas
        total += total * impuesto
        total -= total * descuento
        return total


# Ejemplo de uso (simulación)
class Servicio:
    def __init__(self, nombre, tarifa_base):
        self.nombre = nombre
        self.tarifa_base = tarifa_base


# Crear objeto
servicio = Servicio("portatil", 100)
reserva = Reserva("Juan", servicio, 5)


# Manejo de excepciones

try:
    reserva.confirmar()
    total = reserva.procesar_pago()

    print("Estado:", reserva.estado)
    print("Total a pagar:", total)

except Exception as e:
    print("Error:", e)


# implementación de try / except / else / finally

try:
    cliente = Cliente(...)

except:
    print("Error")

else:
    print("Correcto")

finally:
    print("Proceso finalizado")



# encademaniemto

try:
    ...
except Exception as e:
    raise ReservaError("Error procesando pago") from e

# creación de sistema principal

class SistemaSoftwareFJ:

    def __init__(self):
        self.clientes = []
        self.servicios = []
        self.reservas = []

# registro de ciente

def registrar_cliente(self, cliente):
    self.clientes.append(cliente)

# registro de servicio


def registrar_servicio(self, servicio):
    self.servicios.append(servicio)

# Registro de reserva

def crear_reserva(self, reserva):
    self.reservas.append(reserva)



# -------------------------------
# 1. Cliente válido 
try:
    cliente1 = Cliente(1, "Carlos", "carlos@gmail.com", "3001234567")
    print("Cliente válido creado")
except Exception as e:
    print("Error:", e)


# -------------------------------
# 2. Cliente inválido 
try:
    cliente2 = Cliente(2, "Al", "correo_malo", "12")
    print("Cliente inválido creado")
except Exception as e:
    print("Error en cliente inválido:", e)


# -------------------------------
# 3. Servicio válido 
try:
    servicio1 = Servicio("Excavadora", 100)
    print("Servicio válido creado")
except Exception as e:
    print("Error:", e)


# -------------------------------
# 4. Servicio inválido 
try:
    servicio2 = Servicio("", -50)
    print("Servicio inválido creado")
except Exception as e:
    print("Error en servicio inválido:", e)


# -------------------------------
# 5. Reserva correcta 
try:
    reserva1 = Reserva(cliente1, servicio1, 5)
    print("Reserva correcta creada")
except Exception as e:
    print("Error:", e)


# -------------------------------
# 6. Reserva con horas negativas 
try:
    reserva2 = Reserva(cliente1, servicio1, -3)
    print("Reserva inválida creada")
except Exception as e:
    print("Error en reserva:", e)


# -------------------------------
# 7. Pago correcto 
try:
    total = reserva1.procesar_pago()
    print("Pago correcto:", total)
except Exception as e:
    print("Error:", e)


# -------------------------------
# 8. Cancelación inválida 
try:
    reserva1.cancelar()
    reserva1.cancelar()  # cancelar dos veces → error lógico
    print("Cancelación realizada")
except Exception as e:
    print("Error al cancelar:", e)


# -------------------------------
# 9. Confirmación 
try:
    reserva1.confirmar()
    print("Reserva confirmada:", reserva1.estado)
except Exception as e:
    print("Error:", e)


# -------------------------------
# 10. Procesamiento incorrecto 
try:
    total = reserva1.procesar_pago(descuento=2)  # descuento inválido (>100%)
    print("Pago:", total)
except Exception as e:
    print("Error en procesamiento:", e)

try:

    cliente1 = Cliente(
        1,
        "Carlos",
        "carlos@gmail.com",
        "3001234567"
    )

    sistema.registrar_cliente(cliente1)

    logging.info("Cliente registrado correctamente")

except Exception as e:

    logging.error(f"Error registrando cliente: {e}")

    

    
