from datetime import datetime
from modelos import EnvioNormal, EnvioExpress, EnvioFragil
from persistencia import Persistencia


class GestorEnvios:
    """
    Clase que centraliza la lógica del sistema
    contiene una lista de objetos Envio y delega la persistencia
    a la clase Persistencia
    """

    def __init__(self):
        self._persistencia = Persistencia()
        # Lista interna de objetos Envio (en memoria)
        self._envios = []

    def registrar_envio(self, tipo, remitente, destinatario, peso, distancia, cargo_adicional=0):
        """Crea el objeto correspondientw, lo imprime y lo persiste"""
        if tipo == "1":
            envio = EnvioNormal(remitente, destinatario, peso, distancia)
        elif tipo == "2":
            envio = EnvioExpress(remitente, destinatario, peso, distancia)
        elif tipo == "3":
            envio = EnvioFragil(remitente, destinatario, peso, distancia, cargo_adicional)
        else:
            print("tipo de envío invalido")
            return

        self._envios.append(envio)
        envio.imprimir_ticket()
        self._persistencia.guardar_csv(envio)
        print("envio guardado correctamente en envios.csv")

    def buscar_por_ticket(self, numero_ticket):
        """Busca un envío por número de ticket en el CSV"""
        for registro in self._persistencia.lista_de_envios:
            if registro["ticket"] == numero_ticket:
                return registro
        return None

    def listar_por_fecha(self, fecha_str):
        """Devuelve todos los envíos de una fecha especifica """
        resultados = []
        fecha_buscada = datetime.strptime(fecha_str, "%Y-%m-%d").date()
        for registro in self._persistencia.lista_de_envios:
            fecha_registro = datetime.strptime(registro["fecha"], "%Y-%m-%d %H:%M:%S").date()
            if fecha_registro == fecha_buscada:
                resultados.append(registro)
        return resultados

    def buscar_por_rango(self, fecha_inicio_str, fecha_fin_str):
        """Devuelve todos los envíos dentro de un rango de fechas."""
        resultados = []
        fecha_inicio = datetime.strptime(fecha_inicio_str, "%Y-%m-%d").date()
        fecha_fin = datetime.strptime(fecha_fin_str, "%Y-%m-%d").date()
        for registro in self._persistencia.lista_de_envios:
            fecha_registro = datetime.strptime(registro["fecha"], "%Y-%m-%d %H:%M:%S").date()
            if fecha_inicio <= fecha_registro <= fecha_fin:
                resultados.append(registro)
        return resultados
