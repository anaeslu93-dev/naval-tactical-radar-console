import math

class MotorRadarTactico:
    """
    Representar el motor de cálculo y análisis de trazas de un sistema de radar naval.
    
    Gestionar la clasificación de amenazas analíticas y simular la integración
    con servicios de configuración en la nube.
    """

    def __init__(self):
        """
        Inicializar los parámetros operacionales base del sistema de radar.
        """
        self.rango_maximo_km = 300.0
        self.umbral_alerta_km = 50.0

    def procesar_deteccion(self, distancia_km: float, velocidad_nudos: float) -> dict:
        """
        Procesar el eco recibido por el sensor y clasificar el nivel de riesgo.

        Args:
            distancia_km (float): Distancia del blanco detectado en kilómetros.
            velocidad_nudos (float): Velocidad del blanco detectado en nudos.

        Returns:
            dict: Indicadores de estado, alerta, telemetría y prioridad del blanco.
            
        Raises:
            ValueError: Si la distancia o la velocidad presentan valores negativos.
        """
        # Validar la integridad de los datos de entrada para asegurar tolerancia a fallos
        if distancia_km < 0 or velocidad_nudos < 0:
            raise ValueError("La distancia y la velocidad no pueden ser valores negativos.")
            
        # Filtrar objetivos que se encuentran fuera del alcance operativo del sensor
        if distancia_km > self.rango_maximo_km:
            return {"estado": "FUERA_DE_RANGO", "alerta": False, "prioridad": "BAJA"}

        # Evaluar el nivel de riesgo según la distancia y velocidad del vector
        if distancia_km <= self.umbral_alerta_km:
            alerta = True
            prioridad = "CRÍTICA" if velocidad_nudos > 30 else "ALTA"
        else:
            alerta = False
            prioridad = "MEDIA" if velocidad_nudos > 20 else "BAJA"

        return {
            "estado": "TRACKING",
            "distancia": round(distancia_km, 2),
            "velocidad": round(velocidad_nudos, 2),
            "alerta": alerta,
            "prioridad": prioridad
        }

    def simular_sincronizacion_cloud(self) -> bool:
        """
        Simular la descarga de perfiles de amenazas tácticas desde la infraestructura Cloud.

        Returns:
            bool: Estado de éxito o fallo de la sincronización con el servicio remoto.
        """
        # Conectar con el entorno simulado de AWS/Azure mediante lógica mock local
        try:
            # Actualizar el umbral operativo mediante la directiva remota descargada
            self.umbral_alerta_km = 60.0  
            return True
        except Exception:
            return False