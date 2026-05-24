# Consola Táctica de Radar - Simulador SCOMBA (HMI)

Este repositorio contiene el sistema de simulación funcional para una **Consola de Control de Radar Táctico**, inspirado en los requisitos operativos de la Interfaz Hombre-Máquina (HMI) del sistema **SCOMBA** (Sistema de Combate de los Buques de la Armada). 

El proyecto ha sido diseñado bajo estándares estrictos de ingeniería de software, implementando una arquitectura desacoplada que separa la lógica analítica de sensores de la capa de presentación visual.

---

## Arquitectura y Tecnologías Utilizadas

* **Capa de Presentación (HMI):** Desarrollada con **Python 3.11** y **PyQt6**, aplicando maquetación avanzada mediante hojas de estilo **QSS (Qt Style Sheets)** para emular entornos oscuros (*Dark Mode*) de misiones críticas.
* **Gestión Operacional de Memoria:** Implementación de buffers circulares dinámicos en los componentes de texto (`QTextEdit`) para restringir el consumo de recursos en ejecuciones prolongadas.
* **Simulación Cloud (DevOps):** Módulo de sincronización remota que emula la inyección de directivas operacionales desde arquitecturas en la nube (**AWS Region: eu-west-3**).
* **Calidad de Software (QA):** Cobertura de pruebas unitarias automatizadas mediante el framework **PyTest**.

---

## Estructura del Proyecto

```text
NAVAL TACTICAL RADAR CONSOLE/
├── src/
│   ├── core/
│   │   └── radar_logic.py       # Motor lógico y clasificación de amenazas
│   └── ui/
│       └── main_window.py       # Interfaz gráfica táctica y control de buffers
├── tests/
│   └── test_radar.py            # Batería de pruebas unitarias automatizadas
├── app.py                       # Punto de entrada de la aplicación
└── requirements.txt             # Dependencias del proyecto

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