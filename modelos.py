from abc import ABC, abstractmethod
from datetime import datetime
from interfaces import Imprimible


class Envio(ABC):
    """Clase abstracta base para todos los tipos de envío."""

    def __init__(self, remitente, destinatario, peso, distancia):
        self.remitente = remitente
        self.destinatario = destinatario
        self._peso = peso
        self._distancia = distancia
        self.ticket = datetime.now().strftime("%Y%m%d%H%M%S")
        self.fecha = datetime.now()
        self.costo = self.calcular_costo()

    @abstractmethod
    def calcular_costo(self):
        pass

    """ @abstractmethod
    def imprimir_ticket(self):
        pass    """

    def _costo_base(self):
        return self._peso * 10 + self._distancia * 2

    def tipo(self):
        return self.__class__.__name__


class EnvioNormal(Envio, Imprimible):
    def calcular_costo(self):
        return self._costo_base()

    def imprimir_ticket(self):
        print("TICKET DE ENVÍO NORMAL")
        print(f"  Ticket    : {self.ticket}")
        print(f"  Fecha     : {self.fecha.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"  Tipo      : Envío Normal")
        print(f"  Remitente : {self.remitente}")
        print(f"  Destinat. : {self.destinatario}")
        print(f"  Peso      : {self._peso} kg")
        print(f"  Distancia : {self._distancia} km")
        print(f"  Costo     : ${self.costo:.2f}")


class EnvioExpress(Envio, Imprimible):
    def calcular_costo(self):
        return self._costo_base() * 1.5

    def imprimir_ticket(self):
        print("TICKET DE ENVÍO EXPRESS")
        print(f"  Ticket    : {self.ticket}")
        print(f"  Fecha     : {self.fecha.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"  Tipo      : Envío Express")
        print(f"  Remitente : {self.remitente}")
        print(f"  Destinat. : {self.destinatario}")
        print(f"  Peso      : {self._peso} kg")
        print(f"  Distancia : {self._distancia} km")
        print(f"  Costo     : ${self.costo:.2f}  (incluye 50% express)")


class EnvioFragil(Envio, Imprimible):
    def __init__(self, remitente, destinatario, peso, distancia, cargo_adicional):
        self._cargo_adicional = cargo_adicional
        super().__init__(remitente, destinatario, peso, distancia)

    def calcular_costo(self):
        return self._costo_base() + self._cargo_adicional

    def imprimir_ticket(self):
        print("TICKET DE ENVIO FRAGIL")
        print(f"  Ticket    : {self.ticket}")
        print(f"  Fecha     : {self.fecha.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"  Tipo      : Envío Frágil")
        print(f"  Remitente : {self.remitente}")
        print(f"  Destinat. : {self.destinatario}")
        print(f"  Peso      : {self._peso} kg")
        print(f"  Distancia : {self._distancia} km")
        print(f"  Cargo ad. : ${self._cargo_adicional:.2f}")
        print(f"  Costo     : ${self.costo:.2f}")   