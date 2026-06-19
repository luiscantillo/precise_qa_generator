"""
Módulo para la persistencia de datos.
"""
import pandas as pd
from models.caso_prueba import CasoDePrueba

class GestorExportacion:
    """Maneja la exportación de los casos de prueba a diferentes formatos."""

    @staticmethod
    def exportar_a_excel(lista_casos: list[CasoDePrueba], ruta_archivo: str) -> bool:
        """
        Exporta una lista de Casos de Prueba a un archivo Excel usando pandas.
        Lanza un ValueError si la lista está vacía.
        """
        pass