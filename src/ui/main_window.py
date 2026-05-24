import random
from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTextEdit, QLabel
from PyQt6.QtCore import Qt
from src.core.radar_logic import MotorRadarTactico

class VentanaConsolaRadar(QMainWindow):
    """
    Representar la interfaz gráfica de usuario (HMI) para la consola del radar táctico.
    
    Gestionar la visualización de trazas, interacción con controles operativos
    y presentación de alertas críticas con un diseño industrial avanzado.
    """

    def __init__(self):
        """
        Inicializar los componentes visuales de la interfaz gráfica y el motor lógico.
        """
        super().__init__()
        self.motor = MotorRadarTactico()
        
        # Inicializar contadores y configurar límites estrictos de los buffers visuales
        self.contador_amenazas = 0
        self.max_lineas_log_general = 100
        self.max_lineas_log_amenazas = 10
        
        self.setWindowTitle("⚓ CONSOLA TÁCTICA DE RADAR - SIMULADOR SCOMBA")
        self.setGeometry(100, 100, 1150, 680)
        
        self.configurar_interfaz()
        self.aplicar_estilo_militar()

    def configurar_interfaz(self):
        """
        Configurar la disposición de los widgets, botones y paneles en la ventana.
        """
        self.boton_escanear = QPushButton("🔍 ESCANEAR ESPACIO MARÍTIMO")
        self.boton_cloud = QPushButton("☁️ SINCRONIZAR DIRECTIVAS CLOUD")
        
        self.boton_escanear.setCursor(Qt.CursorShape.PointingHandCursor)
        self.boton_cloud.setCursor(Qt.CursorShape.PointingHandCursor)
        
        self.boton_escanear.clicked.connect(self.ejecutar_escaneo_tactico)
        self.boton_cloud.clicked.connect(self.ejecutar_sincronizacion_cloud)
        
        diseño_botones = QHBoxLayout()
        diseño_botones.addWidget(self.boton_escanear)
        diseño_botones.addWidget(self.boton_cloud)
        diseño_botones.setSpacing(15)
        
        # --- COLUMNA IZQUIERDA: Historial General del Escáner ---
        etiqueta_consola = QLabel("LOG GENERAL DE TELEMETRÍA DEL SENSOR")
        self.pantalla_consola = QTextEdit()
        self.pantalla_consola.setReadOnly(True)
        self.pantalla_consola.append("<span style='color: #64748B;'>--- CONSOLA SCOMBA INICIALIZADA CORRECTAMENTE ---</span>")
        
        columna_izquierda = QVBoxLayout()
        columna_izquierda.addWidget(etiqueta_consola)
        columna_izquierda.addWidget(self.pantalla_consola)
        
        # --- COLUMNA DERECHA: Centro de Evaluación de Amenazas ---
        self.etiqueta_amenazas = QLabel("🎯 AMENAZAS EVALUADAS (ACTIVAS: 0)")
        self.pantalla_amenazas = QTextEdit()
        self.pantalla_amenazas.setReadOnly(True)
        self.pantalla_amenazas.append("<span style='color: #64748B;'>--- MONITOREO DE RIESGO ACTIVO ---</span>")
        
        columna_derecha = QVBoxLayout()
        columna_derecha.addWidget(self.etiqueta_amenazas)
        columna_derecha.addWidget(self.pantalla_amenazas)
        
        panel_central = QHBoxLayout()
        panel_central.addLayout(columna_izquierda, stretch=11)
        panel_central.addLayout(columna_derecha, stretch=9)
        panel_central.setSpacing(20)
        
        # --- BARRA INFERIOR: Métricas de Red e Infraestructura Cloud ---
        self.etiqueta_estado_cloud = QLabel("ESTADO CLOUD: LOCAL OPERATIVO  |  LATENCIA: 0ms  |  REGIÓN: EU-WEST-3 (SPAIN)")
        self.etiqueta_estado_cloud.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        diseño_principal = QVBoxLayout()
        diseño_principal.addLayout(diseño_botones)
        diseño_principal.addLayout(panel_central)
        diseño_principal.addWidget(self.etiqueta_estado_cloud)
        diseño_principal.setContentsMargins(22, 22, 22, 22)
        
        contenedor = QWidget()
        contenedor.setLayout(diseño_principal)
        self.setCentralWidget(contenedor)

    def aplicar_estilo_militar(self):
        """
        Aplicar una hoja de estilos QSS para transformar la estética visual de la consola.
        """
        estilo_qss = """
            QMainWindow {
                background-color: #0B0F19;
            }
            QPushButton {
                background-color: #1E293B;
                color: #38BDF8;
                border: 2px solid #0284C7;
                border-radius: 6px;
                padding: 13px;
                font-family: 'Segoe UI', Arial;
                font-size: 13px;
                font-weight: bold;
                letter-spacing: 0.5px;
            }
            QPushButton:hover {
                background-color: #0F172A;
                border-color: #38BDF8;
                color: #FFFFFF;
            }
            QPushButton:pressed {
                background-color: #0284C7;
            }
            QLabel {
                color: #94A3B8;
                font-family: 'Segoe UI', Arial;
                font-size: 11px;
                font-weight: bold;
                letter-spacing: 1px;
                margin-bottom: 2px;
            }
            QTextEdit {
                background-color: #030712;
                border: 1px solid #1E293B;
                border-radius: 6px;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 13px;
                line-height: 140%;
                padding: 12px;
            }
        """
        self.setStyleSheet(estilo_qss)

    def gestionar_limite_buffer(self, panel_texto: QTextEdit, max_lineas: int):
        """
        Garantizar el control de memoria eliminando las líneas más antiguas del widget de texto.
        """
        cursor = panel_texto.textCursor()
        # Verificar si el recuento de bloques excede el umbral máximo permitido
        while panel_texto.document().blockCount() > max_lineas:
            cursor.movePosition(cursor.MoveOperation.Start)
            cursor.select(cursor.SelectionType.BlockUnderCursor)
            cursor.removeSelectedText()
            cursor.deleteChar() # Suprimir el salto de línea residual

    def ejecutar_escaneo_tactico(self):
        """
        Simular la recepción de señales de un sensor físico y procesar la telemetría.
        """
        distancia_simulada = random.uniform(10.0, 350.0)
        velocidad_simulada = random.uniform(5.0, 45.0)

        try:
            resultado = self.motor.procesar_deteccion(distancia_simulada, velocidad_simulada)
            
            if resultado["estado"] == "FUERA_DE_RANGO":
                linea_html = f"<span style='color: #64748B;'>[INFO] Eco detectado a {round(distancia_simulada, 2)} KM - Fuera de rango operativo.</span>"
                self.pantalla_consola.append(linea_html)
            else:
                color_prioridad = "#4ADE80"
                if resultado["prioridad"] == "ALTA":
                    color_prioridad = "#FB923C"
                elif resultado["prioridad"] == "CRÍTICA":
                    color_prioridad = "#F87171"
                
                linea_html = f"<span style='color: #E2E8F0;'>[TRACKING] Eco -&gt; Distancia: {resultado['distancia']} KM | Velocidad: {resultado['velocidad']} Nds | Prioridad: </span><span style='color: {color_prioridad}; font-weight: bold;'>{resultado['prioridad']}</span>"
                
                if resultado["alerta"]:
                    linea_html += " <span style='color: #FBBF24;'>⚠️</span>"
                
                self.pantalla_consola.append(linea_html)
                
                if resultado["prioridad"] in ["ALTA", "CRÍTICA"]:
                    self.contador_amenazas += 1
                    self.etiqueta_amenazas.setText(f"🎯 AMENAZAS EVALUADAS (ACTIVAS: {self.contador_amenazas})")
                    
                    linea_amenaza = f"<span style='color: #EF4444; font-weight: bold;'>[⚠️ ALERTA]</span><span style='color: #F8FAFC;'> Blanco en vector de colisión - Rango: {resultado['distancia']} KM | Prioridad: </span><span style='color: {color_prioridad}; font-weight: bold;'>{resultado['prioridad']}</span>"
                    self.pantalla_amenazas.append(linea_amenaza)
            
            # Ejecutar el control automático de buffers para mantener limpia la interfaz
            self.gestionar_limite_buffer(self.pantalla_consola, self.max_lineas_log_general)
            self.gestionar_limite_buffer(self.pantalla_amenazas, self.max_lineas_log_amenazas)
            
        except Exception as error:
            self.pantalla_consola.append(f"<span style='color: #EF4444;'>[ERROR] Fallo crítico en procesamiento: {str(error)}</span>")

    def ejecutar_sincronizacion_cloud(self) -> None:
        """
        Sincronizar las directivas operacionales con el entorno local de la nube.
        """
        self.pantalla_consola.append("<span style='color: #38BDF8;'>[CLOUD] Conectando con el servicio de configuración remota...</span>")
        exito = self.motor.simular_sincronizacion_cloud()
        
        if exito:
            self.pantalla_consola.append(f"<span style='color: #34D399; font-weight: bold;'>[💥 ÉXITO] Sincronización Cloud completada. Umbral de alerta ajustado a {self.motor.umbral_alerta_km} KM.</span>")
            self.etiqueta_estado_cloud.setText("ESTADO CLOUD: AWS INSTANCE ACTIVE  |  LATENCIA: 14ms  |  REGIÓN: EU-WEST-3 (SPAIN)")
        else:
            self.pantalla_consola.append("<span style='color: #F87171;'>[ERROR] No se pudo establecer conexión remota con la infraestructura.</span>")
            
        self.gestionar_limite_buffer(self.pantalla_consola, self.max_lineas_log_general)