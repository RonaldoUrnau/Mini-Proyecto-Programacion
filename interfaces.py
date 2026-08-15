from abc import ABC, abstractmethod


class Imprimible(ABC):
    @abstractmethod
    def imprimir_ticket(self):
        pass
