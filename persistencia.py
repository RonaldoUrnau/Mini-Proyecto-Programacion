import csv
import os
from datetime import datetime

ARCHIVO_CSV = "envios.csv"
CAMPOS = ["ticket", "fecha", "tipo", "remitente", "destinatario", "peso", "distancia", "costo"]


class Persistencia:
    """Clase responsable de leer y escribir envíos en el archivo CSV"""

    def __init__(self):
        self.lista_de_envios = self._cargar_csv()

    def _cargar_csv(self):
        """Lee el CSV al iniciar y devuelve la lista de registros."""
        if not os.path.isfile(ARCHIVO_CSV):
            return []
        with open(ARCHIVO_CSV, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def guardar_csv(self, envio):
        """Guarda un nuevo envío en el CSV y lo agrega a la lista interna"""
        archivo_existe = os.path.isfile(ARCHIVO_CSV)
        registro = {
            "ticket": envio.ticket,
            "fecha": envio.fecha.strftime("%Y-%m-%d %H:%M:%S"),
            "tipo": envio.tipo(),
            "remitente": envio.remitente,
            "destinatario": envio.destinatario,
            "peso": envio._peso,
            "distancia": envio._distancia,
            "costo": f"{envio.costo:.2f}",
        }
        with open(ARCHIVO_CSV, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CAMPOS)
            if not archivo_existe:
                writer.writeheader()
            writer.writerow(registro)
        self.lista_de_envios.append(registro)
