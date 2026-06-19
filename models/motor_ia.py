"""
Módulo de integración con Inteligencia Artificial.
Autores: Luis Cantillo Sarmiento, Andres Novoa Galvez
"""
import google.generativeai as genai
import json
from models.caso_prueba import CasoDePrueba

class MotorIA:
    """Encapsula la comunicación con la API de Google Generative AI (Gemini)."""

    def __init__(self, api_key: str):
        self.api_key = api_key
        # Si hay una key válida, configuramos el modelo
        if self.api_key and self.api_key != "TU_API_KEY_AQUI":
            genai.configure(api_key=self.api_key)
            self.modelo = genai.GenerativeModel('gemini-1.5-flash')
        else:
            self.modelo = None

    def generar_casos_desde_texto(self, descripcion_funcionalidad: str) -> list[CasoDePrueba]:
        """Envía un prompt estructurado a la IA para generar casos de prueba en formato JSON."""
        if not self.modelo:
            # Retorna datos simulados si no hay API Key configurada
            return self._generar_mock(descripcion_funcionalidad)
        
        # El Prompt Engineering es la clave aquí
        prompt = (
            "Actúa como un QA Engineer Senior. Genera 3 casos de prueba (1 camino feliz, "
            "1 caso borde, 1 caso negativo) para la siguiente funcionalidad: "
            f"'{descripcion_funcionalidad}'. "
            "Responde ESTRICTAMENTE en formato JSON validado con esta estructura de lista de objetos: "
            '[{"id_caso": "TC01", "titulo": "...", "descripcion": "...", "pasos": ["paso 1", "paso 2"], "resultado_esperado": "..."}]'
        )
        
        try:
            respuesta = self.modelo.generate_content(prompt)
            # Limpiamos posibles formatos extraños que devuelva el LLM (como bloques de código Markdown)
            texto_limpio = respuesta.text.replace('```json', '').replace('```', '').strip()
            datos_json = json.loads(texto_limpio)
            
            # Instanciamos los objetos
            casos = []
            for item in datos_json:
                caso = CasoDePrueba(
                    id_caso=item.get("id_caso", "N/A"),
                    titulo=item.get("titulo", "Sin título"),
                    descripcion=item.get("descripcion", ""),
                    pasos=item.get("pasos", []),
                    resultado_esperado=item.get("resultado_esperado", "")
                )
                casos.append(caso)
            return casos
            
        except Exception as e:
            raise RuntimeError(f"Error al procesar la respuesta de la IA: {str(e)}")

    def _generar_mock(self, descripcion: str) -> list[CasoDePrueba]:
        """Genera objetos simulados para pruebas o cuando no hay internet/API Key."""
        return [
            CasoDePrueba("TC01", "Prueba Base", f"Simulación de {descripcion}", ["Paso 1"], "Funciona correctamente"),
            CasoDePrueba("TC02", "Prueba Negativa", "Simulación de error", ["Paso 1"], "Lanza excepción")
        ]