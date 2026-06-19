"""
Módulo de entidad para los Casos de Prueba.
Autores: Luis Cantillo Sarmiento, Andres Novoa Galvez
"""

class CasoDePrueba:
    """Representa un caso de prueba individual generado por el sistema."""

    def __init__(self, id_caso: str, titulo: str, descripcion: str, pasos: list, resultado_esperado: str):
        self.id_caso = id_caso
        self.titulo = titulo
        self.descripcion = descripcion
        self.pasos = pasos
        self.resultado_esperado = resultado_esperado

    def a_diccionario(self) -> dict:
        """Convierte el objeto en un diccionario para facilitar su exportación a Excel."""
        # Si los pasos son una lista, los unimos con saltos de línea para que se vean bien en la celda
        pasos_formateados = "\n".join(self.pasos) if isinstance(self.pasos, list) else self.pasos
        
        return {
            "ID Caso": self.id_caso,
            "Título": self.titulo,
            "Descripción": self.descripcion,
            "Pasos de Ejecución": pasos_formateados,
            "Resultado Esperado": self.resultado_esperado
        }