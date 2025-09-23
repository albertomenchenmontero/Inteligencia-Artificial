# Inteligencia-Artificial

# 🤖 Proyecto de Inteligencia Artificial – Sistema Difuso (Fuzzy Logic)
 
El objetivo fue implementar un **sistema de inferencia difuso** para la evaluación de riesgo crediticio en clientes, aplicando reglas lingüísticas y conjuntos difusos.

---

## 📂 Contenido del repositorio

- **`MFIS_Classes.py`**  
  Define las **clases principales** del sistema difuso:
  - Variables de entrada (edad, ingresos, activos, historial…).
  - Funciones de pertenencia y conjuntos difusos.
  - Salida de riesgo (`LowR`, `MediumR`, `HighR`).

- **`MFIS_Read_Functions.py`**  
  Funciones auxiliares para **leer datos de entrada** desde ficheros (`Rules.txt`, `InputVarSets.txt`, etc.) y cargarlos en estructuras internas.

- **`results.py`**  
  Programa principal de ejecución:  
  - Carga reglas, aplicaciones y variables.  
  - Aplica el motor de inferencia difusa.  
  - Genera y guarda los resultados en `Results.txt`.

- **Carpeta `Files/`**  
  - **`Applications.txt`** → conjunto de solicitudes de clientes (edad, ingresos, activos, importe solicitado, historial, etc.).  
  - **`InputVarSets.txt`** → definición de **funciones de pertenencia** para cada variable (Young, Adult, Elder; Low, Med, High…).  
  - **`Risks.txt`** → funciones de pertenencia de la variable de salida “Riesgo”.  
  - **`Rules.txt`** → base de reglas difusas (`IF … THEN Risk = …`).  
  - **`Results.txt`** → resultados generados con valores de pertenencia y centroide de riesgo por cada cliente.

- **Memorias en PDF (`Informe del Proyecto IA.pdf`)**  
  Documentos explicativo del diseño del sistema y análisis de resultados.

---

## ▶️ Ejecución

Requisitos: **Python 3.9+**

```bash
# Ejecutar el sistema difuso
python results.py
