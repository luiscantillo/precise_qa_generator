"""
Módulo de interfaz de usuario por consola.
Autores: Luis Cantillo Sarmiento, Andres Novoa Galvez
"""

class InterfazConsola:
    """Maneja la interacción con el usuario a través de la terminal."""

    def mostrar_menu_principal(self) -> str:
        """Muestra las opciones del menú y retorna la selección del usuario."""
        pass

    def solicitar_descripcion(self) -> str:
        """Pide al usuario que describa la funcionalidad a probar."""
        pass

    def mostrar_mensaje(self, mensaje: str) -> None:
        """Imprime un mensaje genérico (éxito, espera, etc.)."""
        pass

    def mostrar_error(self, mensaje_error: str) -> None:
        """Muestra un error formateado al usuario."""
        pass