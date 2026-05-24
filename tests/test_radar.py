import pytest
from src.core.radar_logic import MotorRadarTactico

def test_procesar_deteccion_rango_valido():
    """
    Verificar el correcto procesamiento y clasificación de un blanco dentro del rango operativo.
    """
    motor = MotorRadarTactico()
    # Ejecutar la simulación con un blanco cercano y veloz
    resultado = motor.procesar_deteccion(distancia_km=35.0, velocidad_nudos=38.0)
    
    # Validar que las clasificaciones críticas del motor se cumplan rigurosamente
    assert resultado["estado"] == "TRACKING"
    assert resultado["prioridad"] == "CRÍTICA"
    assert resultado["alerta"] is True

def test_procesar_deteccion_fuera_de_rango():
    """
    Validar que los objetivos que exceden la distancia máxima operativa sean discriminados de forma correcta.
    """
    motor = MotorRadarTactico()
    # Ejecutar el muestreo con un eco simulado a 340 KM (El límite del radar son 300 KM)
    resultado = motor.procesar_deteccion(distancia_km=340.0, velocidad_nudos=20.0)
    
    # Asegurar que el sistema no intente trackear el objetivo lejano
    assert resultado["estado"] == "FUERA_DE_RANGO"
    assert resultado["alerta"] is False

def test_procesar_deteccion_valores_corruptos():
    """
    Asegurar que el motor analítico lance una excepción controlada ante telemetrías imposibles o negativas.
    """
    motor = MotorRadarTactico()
    
    # Comprobar que el sistema de defensa aborta lanzando un ValueError si llega una distancia negativa
    with pytest.raises(ValueError):
        motor.procesar_deteccion(distancia_km=-15.0, velocidad_nudos=25.0)