"""
Módulo controlador principal (MVC).
"""
from models.motor_ia import MotorIA
from models.exportador import GestorExportacion
from views.consola_view import InterfazConsola

class QAController:
    """Coordina el flujo de datos entre la Vista y los Modelos."""

    def __init__(self, vista: InterfazConsola, motor_ia: MotorIA):
        self.vista = vista
        self.motor_ia = motor_ia

    def iniciar(self) -> None:
        """Inicia el ciclo principal de la aplicación."""
        # Aquí irá un bucle while que llame a self.vista.mostrar_menu_principal()
        # y decida qué hacer (generar casos, exportar o salir).
        pass

    def procesar_generacion_casos(self) -> None:
        """Captura la descripción de la vista, llama al modelo IA y exporta."""
        pass