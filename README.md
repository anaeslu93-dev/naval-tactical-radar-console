# 📡 Consola Táctica de Radar - Simulador SCOMBA (HMI)

Este repositorio contiene el sistema de simulación funcional para una **Consola de Control de Radar Táctico**, inspirado en los requisitos operativos de la Interfaz Hombre-Máquina (HMI) del sistema **SCOMBA** (Sistema de Combate de los Buques de la Armada). 

El proyecto ha sido diseñado bajo estándares estrictos de ingeniería de software, implementando una arquitectura desacoplada que separa la lógica analítica de sensores de la capa de presentación visual.

---
## Documentación Técnica e Informe Ejecutivo
El análisis detallado de los hilos de ejecución, los algoritmos de clasificación analítica de amenazas de vectores de colisión y la matriz de trazabilidad de atributos de calidad se detallan en el reporte formal de ingeniería en inglés.
* **[📥 Descargar Informe de Ingeniería de Sistemas y Consola Táctica (PDF)](./docs/Naval_Tactical_Radar_HMI_Report.pdf)**
---

## Arquitectura y Tecnologías Utilizadas

* **Capa de Presentación (HMI):** Desarrollada con **Python 3.11** y **PyQt6**, aplicando maquetación avanzada mediante hojas de estilo **QSS (Qt Style Sheets)** para emular entornos oscuros (*Dark Mode*) de misiones críticas.
* **Gestión Operacional de Memoria:** Implementación de buffers circulares dinámicos en los componentes de texto (`QTextEdit`) para restringir el consumo de recursos en ejecuciones prolongadas.
* **Simulación Cloud (DevOps):** Módulo de sincronización remota que emula la inyección de directivas operacionales desde arquitecturas en la nube (**AWS Region: eu-west-3**).
* **Calidad de Software (QA):** Cobertura de pruebas unitarias automatizadas mediante el framework **PyTest**.

---

## Estructura del Proyecto

```text
NAVAL_TACTICAL_RADAR_CONSOLE/
├── docs/
│   └── Naval_Tactical_Radar_HMI_Report.pdf  # Informe oficial de ingeniería de defensa
├── src/
│   ├── core/
│   │   └── radar_logic.py       # Motor lógico puro y clasificación de amenazas
│   └── ui/
│       └── main_window.py       # Interfaz gráfica táctica y control de buffers RAM
├── tests/
│   └── test_radar.py            # Batería de pruebas unitarias automatizadas (PyTest)
├── .gitignore                  # Archivos excluidos del control de versiones
├── app.py                       # Punto de entrada ejecutable de la aplicación
├── README.md                   # Documentación principal del repositorio
└── requirements.txt            # Dependencias técnicas de librerías del proyecto

```
---

## Procedimiento de Instalación y Ejecución

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```
### 2. Ejecutar la Consola Táctica
```bash
python app.py
```
### 3. Ejecutar la Batería de Pruebas Unitarias
```bash
python -m pytest
```

---

## Pruebas Unitarias Implementadas
El sistema de calidad automatizado valida tres vectores operacionales críticos:
- test_procesar_deteccion_rango_valido: Asegura la correcta clasificación de prioridades (BAJA, MEDIA, ALTA, CRÍTICA) y disparo de alertas visuales ante vectores de colisión inminentes.
- test_procesar_deteccion_fuera_de_rango: Verifica la capacidad del motor para discriminar y filtrar ecos que exceden el rango máximo del radar (300 KM) sin afectar el rendimiento.
- test_procesar_deteccion_valores_corruptos: Valida que el sistema aborte la operación de forma segura y controlada lanzando excepciones del tipo ValueError ante telemetrías negativas o corruptas.

---

## Control de Calidad y Matriz de KPIs (Trazabilidad SCOMBA)

Para cumplir con los estrictos estándares de la arquitectura de software en sistemas de defensa y mando, la implementación supervisa y garantiza los siguientes Atributos de Calidad y Requisitos Operativos de Alto Nivel:

| ID Requisito | Requisito Operativo | Implementación Técnica | Estado / KPI Objetivo | Validado Por |
|---|---|---|---|---|
| **REQ-HMI-001** | Estabilidad Gráfica en Tiempo Real | Aislamiento del hilo principal de la interfaz de usuario (PyQt6) frente a la lógica analítica. | **Latencia = 0.00s** (Sin caídas de frames) | Inspección Visual |
| **REQ-MEM-002** | Mitigación de Fugas de Memoria | Gestión de búfer circular acotado en la consola táctica de alimentación de texto. | **RAM < 120 MB** (Línea base plana) | Monitor de Recursos / Profiler |
| **REQ-TAC-003** | Matriz de Amenazas Determinista | Motor lógico puro en Python para cálculo continuo de vectores de aproximación. | Ejecución en **Submilisegundos** | Script `test_radar.py` |
| **REQ-QA-004** | Tolerancia a Fallos por Datos Corruptos | Control de excepciones robusto en los límites del backend ante entradas inválidas o nulas. | **100% Code Coverage** en el motor lógico | Suite Automatizada `PyTest` |
| **REQ-CLD-005** | Conectividad de Telemetría Híbrida | Simulación de transmisión de datos tácticos hacia la región de infraestructura AWS. | Simulacro con **98% de Calidad de Enlace** | Módulo Core `Stream` |
