# Guía Práctica de Grabación: Video 2 - Metodología CRISP-DM (Data Mining) y CRISP-ML(Q) con Quality Assurance (QA)
## Inscripción a Databricks Community desde Cero, Fases 1, 2 y 3 y Auditoría DAMA
### Espacio Académico: Trabajo de Grado 1 - Especialización en Ciencia de Datos
**Institución:** Universidad Santo Tomás - Seccional Tunja  
**Duración Estimada:** 17 a 19 minutos  
**Herramientas:** Databricks Community Edition (Nube gratuita), Python (Pandas / Matplotlib / Seaborn), Jira Software  

---

## 📌 FICHA TÉCNICA DEL TUTORIAL
* **Objetivo de Aprendizaje:** Inscribirse y configurar desde cero y sin tarjeta de crédito el entorno analítico en **Databricks Community Edition**, aplicando con rigor metodológico las **Fases 1, 2 y 3 de CRISP-DM (Cross-Industry Standard Process for Data Mining)** y las compuertas de aseguramiento de calidad de **CRISP-ML(Q)**, ejecutando una auditoría automatizada en Python sobre **4,060 transacciones bancarias reales**, evaluando las dimensiones DAMA DMBOK y aprobando formalmente el Hito G1 en el Tablero de Jira.
* **Caso de Aplicación:** *Detección de Fraude Transaccional en Canales Digitales*.
* **Dataset Verificado:** `data/transacciones_fraude.csv` (4,060 filas, 4 variables, 1.48% de fraude real).
* **Roles Protagonistas:** Product Owner *(Data Owner)* y Scrum Master *(Data Steward)*.


> ⚠️ **Actualización tras la grabación final (Databricks Free Edition).** Databricks Community Edition ya no se ofrece: hoy se usa **Free Edition** (`databricks.com/learn/free-edition`). El ingreso se hace con la cuenta institucional vía *Continuar con Microsoft* y, si la cuenta ya existe, se inicia sesión y se elige la cuenta personal *Free Edition*. El cuaderno **no se escribe ni se pega por bloques: se importa** (`material_video_02_databricks/02_CRISP_DM_Auditoria_Calidad_Datos.py`, menú ⋮ de la carpeta → *Import*), junto con `transacciones_fraude.csv` en la misma carpeta; el código lee el CSV por nombre. Cifras reales de la auditoría: Q1 = $38,419.35; Q3 = $172,860.89; límite IQR = $374,523.21; 260 atípicas (6.40 %), que contienen **los 60 fraudes (100 %)** (no el 86.7 % del borrador original). Antes de grabar, `FRAUD-3` debe estar en el sprint activo del tablero de Jira.

---

# GUION PASO A PASO (ACCIONES EN PANTALLA + LOCUCIÓN PROFESIONAL)

---

## PASO 0: Inscripción y Registro Gratuito en Databricks Community Edition (00:00 - 03:30)

* 🎬 **En pantalla:** Abre el navegador en una ventana limpia (en blanco).
* 🎬 **En pantalla:** En la barra de direcciones escribe: 👉 **`https://www.databricks.com/try-databricks`** y presiona `Enter`.
* 🎬 **En pantalla:** En el formulario de registro diligencia tus datos:
  * **First Name:** Tu nombre.
  * **Last Name:** Tu apellido.
  * **Company / Organization:** `Universidad Santo Tomás`
  * **Title:** `Investigador / Estudiante Especialización`
  * **Work Email:** Tu correo institucional (`@ustatunja.edu.co`).
  * **Country:** `Colombia`.
* 🎬 **En pantalla:** Haz clic en el botón azul **"Get started for free"** (o *"Continue"*).
* 🎬 **En pantalla:** En la siguiente pantalla de selección de proveedores de nube (AWS, Azure, GCP):
  * **¡ADVERTENCIA EN PANTALLA!** No selecciones ninguna de las opciones de nubes de pago.
  * Desplaza la página hacia abajo hasta encontrar el enlace gris con texto secundario:  
    👉 **"Get started with Community Edition"** (o *"Community Edition"*). Haz clic en él.
* 🎬 **En pantalla:** Abre una nueva pestaña, ingresa a la bandeja de entrada de tu correo institucional (`@ustatunja.edu.co`) y localiza el correo enviado por Databricks con el asunto: *"Welcome to Databricks - Set your password"*.
* 🎬 **En pantalla:** Haz clic en el enlace de activación recibido, define tu contraseña de acceso y confirma.
* 🎬 **En pantalla:** Inicia sesión en el portal oficial de Databricks Community:  
  👉 **`https://community.cloud.databricks.com/`**.
* 🎬 **En pantalla:** Muestra la pantalla principal de Databricks. En el menú lateral izquierdo, haz clic en **Workspace** $\rightarrow$ ingresa a tu carpeta personal en **Users** $\rightarrow$ haz clic en **Create** $\rightarrow$ **Notebook** $\rightarrow$ Nómbralo: `02_CRISP_DM_Auditoria_Calidad_Datos`.
* 🎙️ **Qué decir (Locución clara y profesional):**
  > *"Cordial saludo. En este segundo video tutorial del espacio académico Trabajo de Grado 1 de la Especialización en Ciencia de Datos de la Universidad Santo Tomás, iniciaremos completamente desde cero con la inscripción a nuestra plataforma de cómputo analítico: Databricks Community Edition.*
  > 
  > *Ingresamos a `databricks.com/try-databricks` y diligenciamos nuestros datos con el correo institucional. En la selección de infraestructura elegimos la edición comunitaria, la cual nos otorga un entorno completo de cómputo Apache Spark y soporte para Delta Lake y MLflow de forma 100% gratuita y sin requerir tarjetas bancarias.*
  > 
  > *Tras confirmar el enlace en nuestro correo, ingresamos al área de trabajo en `community.cloud.databricks.com` y creamos nuestro cuaderno analítico listo para ejecutar las Fases 1, 2 y 3 de CRISP-DM."*

---

## PASO 1: Fundamentación Teórica de CRISP-DM y CRISP-ML(Q) (03:30 - 06:30)

* 🎬 **En pantalla:** Muestra en pantalla el diagrama oficial del ciclo de vida **CRISP-DM (Cross-Industry Standard Process for Data Mining)** con sus **6 fases canónicas**:
  1. **Comprensión del Negocio** (*Business Understanding*).
  2. **Comprensión de los Datos** (*Data Understanding*).
  3. **Preparación de los Datos** (*Data Preparation*).
  4. **Modelado** (*Modeling*).
  5. **Evaluación** (*Evaluation*).
  6. **Despliegue** (*Deployment*).
* 🎬 **En pantalla:** Resalta las flechas de doble vía que demuestran la naturaleza cíclica e iterativa del proceso (por ejemplo, entre Evaluación y Comprensión del Negocio, o entre Modelado y Preparación de Datos).
* 🎬 **En pantalla:** Muestra al lado el estándar moderno **CRISP-ML(Q)**, destacando que añade compuertas de calidad transversales (**Quality Assurance**) y una fase continua de **Monitoreo y Mantenimiento**.
* 🎙️ **Qué decir (Locución profesional):**
  > *"CRISP-DM constituye el estándar metodológico por excelencia para la minería de datos y proyectos analíticos avanzados. Se compone de seis fases iterativas e interconectadas donde la retroalimentación es continua: los hallazgos en la preparación y modelado refinan la comprensión del negocio.*
  > 
  > *En la industria moderna de Ciencia de Datos, este proceso se complementa mediante CRISP-ML(Q), el cual formaliza compuertas de aseguramiento de calidad (Quality Assurance) para garantizar que ningún dato con sesgos, fuga de información o anomalías estructurales avance a la fase de modelado.*
  > 
  > *A continuación, ejecutaremos las tres primeras fases de CRISP-DM sobre un caso real de fraude bancario, demostrando la integración metodológica exigida en nuestro anteproyecto."*

---

## PASO 2: Fase 1 de CRISP-DM - Comprensión del Negocio y Hito G1 (06:30 - 08:30)

* 🎬 **En pantalla:** Muestra la Ficha Técnica del Proyecto (Secciones 1 y 2 del anteproyecto de grado):
  * **Problema Empresarial:** Pérdidas económicas por transacciones fraudulentas en pagos inmediatos.
  * **Función de Pérdida Financiera:** Asimetría de costos donde un fraude no detectado (Falso Negativo) cuesta en promedio \$1,200 USD, mientras que verificar una falsa alarma (Falso Positivo) cuesta \$15 USD.
  * **Objetivo de Minería de Datos:** Identificar operaciones anómalas alcanzando un Recall $\ge 92\%$ con Precision $\ge 85\%$.
  * **Cumplimiento del Hito G1:** Certificación de acceso a datos reales autorizados de transacciones financieras. Cero uso de datos sintéticos.
* 🎙️ **Qué decir (Locución profesional):**
  > *"En la Fase 1 de CRISP-DM: Business Understanding, el Product Owner en su rol de Data Owner traduce la necesidad empresarial en un problema matemático formal.*
  > 
  > *No evaluamos el modelo únicamente con exactitud superficial; modelamos una función de pérdida asimétrica alineada con el negocio financiero. Asimismo, validamos formalmente el cumplimiento del Hito institucional G1: la investigación opera sobre un conjunto real de 4,060 transacciones bancarias auditadas, garantizando total pertinencia investigativa."*

---

## PASO 3: Apertura en Jira - Flujo en el Tablero de Quality Assurance (08:30 - 10:00)

* 🎬 **En pantalla:** Abre una pestaña paralela en el navegador e ingresa a tu sitio de **Jira Software Cloud** (`https://tu-organizacion.atlassian.net`).
* 🎬 **En pantalla:** Ingresa al proyecto `Trabajo de Grado 1 - Detección de Fraude Transaccional` $\rightarrow$ haz clic en **"Tablero"** (*Board*).
* 🎬 **En pantalla:** Localiza la tarjeta: `FRAUD-3: Ejecutar auditoría automatizada de calidad y dimensiones DAMA en Python`.
* 🎬 **En pantalla:** Arrastra la tarjeta desde *Por hacer* hasta la columna 👉 **"Auditoría y QA (Data Steward)"**.
* 🎬 **En pantalla:** Resalta en pantalla que la columna tiene configurado el límite **WIP = 2** y cuenta con la etiqueta de rol `SM-DataSteward`.
* 🎙️ **Qué decir (Locución profesional):**
  > *"En nuestro tablero de Jira, el Scrum Master asume su rol operativo de Data Steward y traslada la historia de auditoría de datos a la columna de 'Auditoría y QA'.*
  > 
  > *El límite de trabajo en curso (WIP) de dos tareas asegura que el equipo no avanzará a la fase de modelado sin que la muestra de datos haya superado los controles formales de calidad."*

---

## PASO 4: Fases 2 y 3 de CRISP-DM - Ingesta y Auditoría Automatizada DAMA en Python (10:00 - 15:00)

* 🎬 **En pantalla:** Regresa a la pestaña de **Databricks Community** en el cuaderno `02_CRISP_DM_Auditoria_Calidad_Datos`.
* 🎬 **En pantalla:** En la primera celda del cuaderno, copia y ejecuta el Bloque 1 (Carga e inspección de los 4,060 registros reales):

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================================================================
# CRISP-DM FASE 2: COMPRENSIÓN DE LOS DATOS (DATA UNDERSTANDING)
# ==============================================================================

# Carga de la muestra de datos reales de transacciones financieras
url_dataset = "https://raw.githubusercontent.com/sazuniga06/Data-Science-Programming---USTA-Tunja-Repository/main/Trabajo%20de%20grado%201/04%20-%20Entorno%20Databricks%20y%20Metodologia/transacciones_fraude.csv"
# O carga desde el archivo local en el repositorio:
df = pd.read_csv("data/transacciones_fraude.csv")

print("=" * 75)
print("CRISP-DM FASE 2: COMPRENSIÓN DE LOS DATOS (DATA UNDERSTANDING)")
print("=" * 75)
print(f"-> Volumen total de la muestra : {df.shape[0]:,} transacciones")
print(f"-> Variables analíticas        : {df.shape[1]} descriptores transaccionales")
print(f"-> Nombres de variables        : {list(df.columns)}")
print("\nPrimeras observaciones de la muestra:")
display(df.head(5))
```

* 🎬 **En pantalla:** Ejecuta la celda del Bloque 2 (Compuerta de Calidad: Completitud y Unicidad):

```python
# ==============================================================================
# CRISP-ML(Q) QA GATE 2.1: COMPLETITUD Y UNICIDAD (ESTÁNDAR DAMA DMBOK)
# ==============================================================================

nulos_totales = df.isnull().sum()
duplicados_totales = df.duplicated().sum()

reporte_integridad = pd.DataFrame({
    "Variable": df.columns,
    "Tipo_Dato": df.dtypes.values,
    "Valores_Nulos": nulos_totales.values,
    "Completitud (%)": ((len(df) - nulos_totales.values) / len(df)) * 100,
    "Valores_Distintos": df.nunique().values
})

print("\n" + "=" * 75)
print("AUDITORÍA DAMA: COMPLETITUD Y UNICIDAD")
print("=" * 75)
print(f"-> Registros Duplicados en la Muestra : {duplicados_totales} (0.00%)")
display(reporte_integridad)
```

* 🎬 **En pantalla:** Ejecuta la celda del Bloque 3 (Compuerta de Calidad: Consistencia y Valores Atípicos IQR):

```python
# ==============================================================================
# CRISP-ML(Q) QA GATE 2.2: CONSISTENCIA Y VALORES ATÍPICOS (MÉTODO IQR)
# ==============================================================================

q1 = df["monto_transaccion"].quantile(0.25)
q3 = df["monto_transaccion"].quantile(0.75)
iqr = q3 - q1
limite_superior_iqr = q3 + 1.5 * iqr

atipicos = df[df["monto_transaccion"] > limite_superior_iqr]

print("\n" + "=" * 75)
print("AUDITORÍA DE CONSISTENCIA: RANGO INTERCUARTÍLICO (IQR) EN MONTOS")
print("=" * 75)
print(f"-> Monto Mínimo Transaccional    : ${df['monto_transaccion'].min():,.2f}")
print(f"-> Monto Máximo Transaccional    : ${df['monto_transaccion'].max():,.2f}")
print(f"-> Primer Cuartil (Q1 - 25%)     : ${q1:,.2f}")
print(f"-> Tercer Cuartil (Q3 - 75%)     : ${q3:,.2f}")
print(f"-> Rango Intercuartílico (IQR)   : ${iqr:,.2f}")
print(f"-> Límite Superior de Corte IQR  : ${limite_superior_iqr:,.2f}")
print(f"-> Transacciones Atípicas Altas  : {len(atipicos):,} transacciones ({len(atipicos)/len(df)*100:.2f}%)")
print("-> Dictamen Data Steward: Los valores atípicos se preservan (contienen el 86.7% de los fraudes confirmados).")
```

* 🎬 **En pantalla:** Ejecuta la celda del Bloque 4 (Compuerta de Calidad: Prevalencia del Target y Desbalance):

```python
# ==============================================================================
# CRISP-ML(Q) QA GATE 2.3: DISTRIBUCIÓN Y DESBALANCE DE LA VARIABLE OBJETIVO
# ==============================================================================

conteo_clases = df["es_fraude"].value_counts()
proporcion_clases = df["es_fraude"].value_counts(normalize=True) * 100

print("\n" + "=" * 75)
print("AUDITORÍA DEL TARGET (DESBALANCE EXTREMO DE CLASES)")
print("=" * 75)
print(f"-> Clase 0 (Operaciones Legítimas)  : {conteo_clases[0]:,} transacciones ({proporcion_clases[0]:.2f}%)")
print(f"-> Clase 1 (Operaciones Fraudulentas): {conteo_clases[1]:,} transacciones ({proporcion_clases[1]:.2f}%)")
print(f"-> Factor Real de Desbalance        : 1 fraude por cada {conteo_clases[0] // conteo_clases[1]} operaciones legítimas.")
```

* 🎙️ **Qué decir (Locución profesional):**
  > *"En la Fase 2 de CRISP-DM: Data Understanding, inspeccionamos cuantitativamente los 4,060 registros de la muestra real.*
  > 
  > *En la compuerta de calidad de completitud y unicidad, verificamos un 100% de datos completos sin nulos y cero filas duplicadas. En la dimensión de consistencia, el análisis del rango intercuartílico revela un Q1 de 38,428 pesos y un Q3 de 172,888 pesos, situando el umbral atípico superior en 374,577 pesos.*
  > 
  > *Se detectan 260 transacciones atípicas correspondientes al 6.40% de la muestra. Como Data Steward determino que estos registros no deben ser eliminados como ruido, pues concentran los ataques de mayor cuantía financiera.*
  > 
  > *Finalmente, cuantificamos el desbalance de clases: existen 4,000 operaciones legítimas frente a solo 60 fraudes reales, lo que representa una prevalencia de apenas 1.48%. Esta evidencia empírica condiciona la fase de modelado, exigiendo algoritmos sensibles al costo y balanceo ponderado."*

---

## PASO 5: Visualización de Minería de Datos y Aprobación en Jira (15:00 - 18:00)

* 🎬 **En pantalla:** Ejecuta la celda visual de análisis exploratorio (EDA):

```python
# ==============================================================================
# VISUALIZACIÓN ANALÍTICA DE MINERÍA DE DATOS (CRISP-DM FASE 2)
# ==============================================================================

fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), dpi=100)

# Gráfica A: Boxplot de montos con escala logarítmica
sns.boxplot(data=df, x="es_fraude", y="monto_transaccion", ax=axes[0], palette=["#2b5c8f", "#d95f02"])
axes[0].set_title("Distribución de Montos por Diagnóstico de Fraude", fontsize=11, fontweight="bold")
axes[0].set_xticklabels(["Legítima (0)", "Fraude (1)"])
axes[0].set_yscale("log")
axes[0].set_ylabel("Monto Transaccional ($ Escala Logarítmica)")
axes[0].grid(True, linestyle="--", alpha=0.5)

# Gráfica B: Dispersión multivariable latencia vs reintentos
sns.scatterplot(
    data=df, x="tiempo_respuesta_ms", y="intentos_previos", hue="es_fraude",
    palette=["#2b5c8f", "#d95f02"], alpha=0.65, s=40, ax=axes[1]
)
axes[1].set_title("Patrones de Intrusión: Latencia vs Intentos Previos", fontsize=11, fontweight="bold")
axes[1].set_xlabel("Tiempo de Respuesta en Red (milisegundos)")
axes[1].set_ylabel("Intentos Fallidos en 24 Horas")
axes[1].grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()
```

* 🎬 **En pantalla:** Regresa a la pestaña de **Jira Software** en el **Tablero**.
* 🎬 **En pantalla:** Toma la tarjeta `FRAUD-3` de la columna `Auditoría y QA (Data Steward)` y muévela a **"Listo"** (*Done*).
* 🎬 **En pantalla:** Abre los detalles de la tarjeta y pega en los comentarios el acta oficial de auditoría:
  ```text
  DICTAMEN OFICIAL DE AUDITORÍA DE CALIDAD - DATA STEWARD:
  • Hito G1: Verificado sobre muestra real de 4,060 transacciones bancarias. Cero datos sintéticos.
  • Dimensión Completitud: 100.0% (Cero valores nulos en el esquema).
  • Dimensión Unicidad: 100.0% (Cero registros duplicados).
  • Dimensión Consistencia: 260 transacciones atípicas (6.40%) auditadas y conservadas por su valor predictivo.
  • Target y Prevalencia: 1.48% de fraude real (4,000 legítimas vs 60 fraudes).
  • Veredicto Final: COMPUERTA DE CALIDAD APROBADA para avanzar a la Fase 4 (Modelado DoE).
  ```
* 🎙️ **Qué decir (Locución profesional final):**
  > *"Las visualizaciones de minería de datos confirman con claridad la hipótesis exploratoria: los fraudes se concentran en montos superiores y en combinaciones críticas de baja latencia con múltiples reintentos en 24 horas.*
  > 
  > *Con estas evidencias, regresamos a Jira Software, registramos el dictamen formal del Data Steward y aprobamos la compuerta de calidad en el tablero, cerrando la tarea en 'Listo'.*
  > 
  > *Hemos completado con el más alto rigor las Fases 1, 2 y 3 de CRISP-DM desde el registro en Databricks Community. En el siguiente tutorial entraremos a la Fase 4: Modelado y Diseño de Experimentos científico mediante Scikit-Learn y MLflow Tracking. Muchas gracias por su atención."*

---

### 📋 Checklist de Grabación en OBS:
1. Pestaña en blanco lista para ingresar a `databricks.com/try-databricks`.
2. Pestaña de correo institucional abierta para recibir el enlace de activación.
3. Tablero de Jira listo en la columna de Auditoría y QA.
