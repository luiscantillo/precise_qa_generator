"""
Módulo de integración con Inteligencia Artificial.
"""
import google.generativeai as genai
from models.caso_prueba import CasoDePrueba

class MotorIA:
    """Encapsula la comunicación con la API de Google Generative AI."""

    def __init__(self, api_key: str):
        """Inicializa el modelo de IA con la clave de acceso."""
        pass

    def generar_casos_desde_texto(self, descripcion_funcionalidad: str) -> list[CasoDePrueba]:
        """
        Envía un prompt a la IA y convierte la respuesta JSON en una lista de objetos CasoDePrueba.
        
        Args:
            descripcion_funcionalidad (str): Descripción en lenguaje natural.
            
        Returns:
            list[CasoDePrueba]: Lista de objetos instanciados.
        """
        pass