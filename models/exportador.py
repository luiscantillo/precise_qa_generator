"""
Módulo para la persistencia de datos (Exportación).
Autores: Luis Cantillo Sarmiento, Andres Novoa Galvez
"""
import pandas as pd
from models.caso_prueba import CasoDePrueba

class GestorExportacion:
    """Maneja la exportación de los casos de prueba a formato Excel."""

    @staticmethod
    def exportar_a_excel(lista_casos: list[CasoDePrueba], ruta_archivo: str) -> bool:
        """
        Exporta los objetos a un archivo .xlsx.
        Lanza ValueError si la lista está vacía (Útil para nuestra prueba inválida en pytest).
        """
        if not lista_casos:
            raise ValueError("La lista de casos de prueba está vacía. No hay nada que exportar.")
        
        # 1. Transformamos cada objeto en un diccionario
        datos = [caso.a_diccionario() for caso in lista_casos]
        
        # 2. Creamos un DataFrame (tabla estructurada) de pandas
        df = pd.DataFrame(datos)
        
        # 3. Guardamos el DataFrame como Excel
        df.to_excel(ruta_archivo, index=False)
        
        return True