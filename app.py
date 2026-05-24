import sys
from PyQt6.QtWidgets import QApplication
from src.ui.main_window import VentanaConsolaRadar

def iniciar_aplicacion_tactica():
    """
    Arrancar y gestionar el ciclo de vida de la aplicación de la consola de radar.
    
    Inicializar el contexto gráfico de PyQt6, instanciar la interfaz
    de usuario y asegurar el cierre controlado del sistema.
    """
    # Inicializar el motor gráfico de la aplicación PyQt6
    app = QApplication(sys.argv)
    
    # Instanciar la ventana principal de la consola de control radar
    consola_radar = VentanaConsolaRadar()
    consola_radar.show()
    
    # Ejecutar el bucle principal de eventos del sistema operativo y gestionar la salida
    sys.exit(app.exec())

if __name__ == "__main__":
    iniciar_aplicacion_tactica()