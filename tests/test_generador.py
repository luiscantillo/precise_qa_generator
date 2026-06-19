import pytest
from models.caso_prueba import CasoDePrueba
from models.exportador import GestorExportacion

def test_instanciacion_caso_prueba_valido():
    """Prueba Válida 1: Verifica que el modelo se cree correctamente."""
    caso = CasoDePrueba("TC01", "Login", "Prueba login", ["Paso 1"], "Éxito")
    assert caso.id_caso == "TC01"
    assert isinstance(caso.pasos, list)

def test_diccionario_caso_prueba_valido():
    """Prueba Válida 2: Verifica la conversión a diccionario para pandas."""
    caso = CasoDePrueba("TC02", "Logout", "Prueba logout", ["Paso 1"], "Éxito")
    diccionario = caso.a_diccionario()
    # Aquí irá el assert para comprobar que el diccionario tiene las llaves correctas
    pass

def test_exportacion_lista_vacia_invalida():
    """Prueba Inválida 1: Verifica que falle si se intenta exportar una lista vacía."""
    with pytest.raises(ValueError):
         GestorExportacion.exportar_a_excel([], "ruta_falsa.xlsx")