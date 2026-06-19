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
        """Convierte el objeto en un diccionario para facilitar su exportación."""
        pass