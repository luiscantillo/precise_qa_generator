"""
Punto de entrada de PreciseQA Test Generator.
"""
from views.consola_view import InterfazConsola
from models.motor_ia import MotorIA
from controllers.qa_controller import QAController

def main():
    # 1. Instanciar la Vista
    vista = InterfazConsola()
    
    # 2. Instanciar el Modelo (Reemplazar con tu API Key real en el futuro)
    motor = MotorIA(api_key="TU_API_KEY_AQUI")
    
    # 3. Instanciar el Controlador pasándole Vista y Modelo
    controlador = QAController(vista, motor)
    
    # 4. Arrancar la aplicación
    controlador.iniciar()

if __name__ == "__main__":
    main()