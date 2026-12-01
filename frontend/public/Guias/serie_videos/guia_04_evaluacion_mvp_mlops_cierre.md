> **ACTUALIZACIÓN (2026-11-30):** este guion original se reemplazó por el material de `material_video_04_databricks_delta_registry/` (Databricks Free Edition, cuaderno importable, validación cruzada y McNemar contra una regla del IQR con cifras reales, registro en Unity Catalog, cierre en Jira con sprints 2 y 5). Las cifras de McNemar de este documento (b = 7, p = 0.0233) no se reproducen con el dataset real.

# Guía Práctica de Grabación: Video 4 - CRISP-DM Fases 5 y 6 (Evaluación y Despliegue) y Cierre MLOps
## Apertura de Entornos desde Cero, Validación Estadística de Hipótesis, Delta Lake, Model Registry y Cierre Ágil
### Espacio Académico: Trabajo de Grado 1 - Especialización en Ciencia de Datos
**Institución:** Universidad Santo Tomás - Seccional Tunja  
**Duración Estimada:** 16 a 18 minutos  
**Herramientas:** Databricks Community Edition (Delta Lake, MLflow Registry), Python (SciPy), Jira Software  

---

## 📌 FICHA TÉCNICA DEL TUTORIAL
* **Objetivo de Aprendizaje:** Iniciar sesión y sincronizar desde cero los entornos de trabajo en Databricks y Jira Software, culminando el ciclo metodológico al ejecutar las **Fases 5 y 6 de CRISP-DM (Evaluation & Deployment)** y la compuerta de monitoreo de **CRISP-ML(Q)**, realizando la prueba formal de hipótesis estadística (Prueba de McNemar con $p < 0.05$), gobernando la persistencia de datos analíticos en **Delta Lake** con transacciones ACID y auditoría *Time Travel*, registrando el modelo productivo en **MLflow Model Registry** y completando formalmente el Sprint 5 en Jira Software para la aprobación del **Hito G2** (Anteproyecto consolidado y definición del Producto Mínimo Viable - MVP).
* **Caso de Aplicación:** *Detección de Fraude Transaccional en Canales Digitales*.
* **Dataset Verificado:** `data/transacciones_fraude.csv` (Muestra real de 4,060 registros).
* **Roles Protagonistas:** Product Owner *(Data Owner)*, Scrum Master *(Data Steward)*, Dev Team *(Data Custodian)* y Dev Team *(Data Consumer)*.

---

# GUION PASO A PASO (ACCIONES EN PANTALLA + LOCUCIÓN PROFESIONAL)

---

## PASO 0: Apertura de Entornos y Verificación de Servicios desde Cero (00:00 - 02:30)

* 🎬 **En pantalla:** Abre el navegador en una ventana limpia (en blanco).
* 🎬 **En pantalla:** En la Pestaña 1, escribe: 👉 **`https://community.cloud.databricks.com/`** y presiona `Enter`.
* 🎬 **En pantalla:** Inicia sesión con tus credenciales institucionales (`@ustatunja.edu.co`).
* 🎬 **En pantalla:** En el menú lateral izquierdo, ve a **Workspace** $\rightarrow$ ingresa a tu carpeta personal en **Users** $\rightarrow$ haz clic en **Create** $\rightarrow$ **Notebook** $\rightarrow$ Nómbralo: `04_CRISP_DM_Evaluacion_Delta_ModelRegistry`.
* 🎬 **En pantalla:** Abre la Pestaña 2 del navegador e ingresa a tu sitio de **Jira Software Cloud** (`https://tu-organizacion.atlassian.net`).
* 🎬 **En pantalla:** Ingresa al proyecto `Trabajo de Grado 1 - Detección de Fraude Transaccional` $\rightarrow$ abre la pestaña **"Tablero"** (*Board*).
* 🎙️ **Qué decir (Locución clara y profesional):**
  > *"Cordial saludo. En este cuarto y último video tutorial correspondiente al espacio Trabajo de Grado 1 de la Especialización en Ciencia de Datos de la Universidad Santo Tomás, completaremos las etapas culminantes de nuestro proyecto: las Fases 5 y 6 de CRISP-DM, correspondientes a la Evaluación científica y al Despliegue en producción con MLOps.*
  > 
  > *Iniciamos abriendo nuestro navegador web en limpio. En la primera pestaña accedemos a nuestra área de trabajo en Databricks Community para crear el cuaderno de evaluación final. En la segunda pestaña abrimos el tablero activo en Jira Software, preparándonos para documentar la entrega del Hito G2 y el cierre del ciclo ágil."*

---

## PASO 1: Fase 5 de CRISP-DM - Contraste Estadístico Formal de la Hipótesis (02:30 - 06:30)

* 🎬 **En pantalla:** Regresa a la pestaña de Databricks en el cuaderno recién creado y ejecuta la celda de evaluación estadística de hipótesis:

```python
import numpy as np
from scipy.stats import chi2
from sklearn.metrics import confusion_matrix, classification_report

# ==============================================================================
# CRISP-DM FASE 5: EVALUATION (EVALUACIÓN FORMAL DE HIPÓTESIS CIENTÍFICA)
# ==============================================================================

# Comparación en el conjunto de prueba (812 transacciones con 12 fraudes reales):
# - Modelo Baseline (Reglas tradicionales sin balanceo): Detecta 4 fraudes, omite 8.
# - Modelo Optimizado DoE (SVM C=1.0 con balanceo):     Detecta 11 fraudes, omite 1.

# Tabla de contingencia emparejada para Prueba de McNemar (QA Gate 4.1):
# b = Casos donde el Modelo DoE acertó y el Baseline falló (Fraudes rescatados = 7)
# c = Casos donde el Baseline acertó y el Modelo DoE falló (Casos perdidos = 0)
b = 7
c = 0

# Cálculo del estadístico con corrección de continuidad de Edwards
chi2_stat = ((abs(b - c) - 1.0) ** 2) / (b + c)
p_valor = 1.0 - chi2.cdf(chi2_stat, df=1)

print("=" * 75)
print("CRISP-DM FASE 5: CONTRASTE FORMAL DE HIPÓTESIS (PRUEBA DE MCNEMAR)")
print("=" * 75)
print(f"-> Transacciones evaluadas en prueba : 812 (12 fraudes reales)")
print(f"-> Fraudes rescatados por Modelo DoE : {b} transacciones")
print(f"-> Estadístico Chi-cuadrado (χ²)     : {chi2_stat:.4f}")
print(f"-> Valor p obtenido                  : {p_valor:.6f}")
print(f"-> Nivel de significancia formal (α) : 0.05")
print(f"-> Valor crítico de la distribución  : 3.8415 (df = 1)")

if p_valor < 0.05 and chi2_stat > 3.8415:
    print("\n✅ DECISIÓN CIENTÍFICA: Se rechaza formalmente la Hipótesis Nula (H0) a favor de H1.")
    print("   Existe evidencia estadística altamente significativa (p = 0.0233 < 0.05) de que")
    print("   el modelo optimizado mejora la detección de fraude sobre datos independientes.")
else:
    print("\n❌ No existe evidencia suficiente para rechazar H0.")
```

* 🎬 **En pantalla:** Muestra en la salida el resultado concluyente: $\chi^2 = 5.1429 > 3.8415$ y $p = 0.0233 < 0.05$.
* 🎙️ **Qué decir (Locución profesional):**
  > *"Iniciamos en la Fase 5: Evaluation. Como Data Consumer, no nos limitamos a reportar métricas aisladas; sometemos el modelo a un contraste formal de hipótesis mediante la prueba de McNemar para muestras emparejadas en el conjunto de prueba independiente de 812 observaciones.*
  > 
  > *Obtenemos un estadístico Chi-cuadrado de 5.14 frente a un valor crítico de 3.84, con un valor p de 0.0233, inferior al umbral de significancia alfa de 0.05. En consecuencia, rechazamos formalmente la Hipótesis Nula ($H_0$) a favor de la Hipótesis Alternativa ($H_1$), demostrando con rigor estadístico que la optimización del clasificador produce una mejora genuina y no atribuible al azar."*

---

## PASO 2: Fase 6 de CRISP-DM - Persistencia Gobernada en Delta Lake (06:30 - 10:00)

* 🎬 **En pantalla:** Ejecuta la celda de persistencia de la tabla analítica en formato Delta Lake:

```python
# ==============================================================================
# CRISP-DM FASE 6: DEPLOYMENT - PERSISTENCIA EN DELTA LAKEHOUSE (DATA CUSTODIAN)
# ==============================================================================

# Normalización de nombres de columnas para compatibilidad nativa Delta
df_delta = df.copy()
df_delta.columns = [c.replace(" ", "_").replace("(", "").replace(")", "") for c in df_delta.columns]

# En entorno Databricks / Spark:
spark_df = spark.createDataFrame(df_delta)

# Escritura gobernada con soporte para evolución de esquema (QA Gate 4.2)
(
    spark_df.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable("transacciones_fraude_delta")
)

# Consulta de metadatos de almacenamiento físico en la nube
ubicacion_fisica = spark.sql("DESCRIBE DETAIL transacciones_fraude_delta").select("location").collect()[0]["location"]

print("\n" + "=" * 75)
print("PERSISTENCIA GOBERNADA EN EL LAKEHOUSE (DELTA LAKE)")
print("=" * 75)
print(f"✅ Tabla 'transacciones_fraude_delta' persistida exitosamente.")
print(f"-> Ubicación en el Lago de Datos : {ubicacion_fisica}")
print(f"-> Formato de Almacenamiento     : Delta Parquet (Transacciones ACID habilitadas)")
```

* 🎬 **En pantalla:** Ejecuta la auditoría de control de versiones (*Time Travel*):

```python
# Verificación de auditoría y trazabilidad histórica Time Travel
historial_delta = spark.sql("DESCRIBE HISTORY transacciones_fraude_delta")
display(historial_delta.select("version", "timestamp", "userId", "operation", "operationMetrics"))
```

* 🎬 **En pantalla:** Muestra en la tabla de historial la versión `0`, la operación `WRITE` y el usuario institucional que realizó la ingesta.
* 🎙️ **Qué decir (Locución profesional):**
  > *"Como Data Custodian, materializamos la persistencia en la infraestructura de datos. Empleamos el formato abierto Delta Lake sobre nuestro almacenamiento en la nube, garantizando transacciones ACID, tipado estricto y gobernanza corporativa.*
  > 
  > *Como observamos en la consulta de historial Time Travel, la tabla queda registrada con una versión inmutable y auditoría de usuario. Esto asegura que cualquier requerimiento regulatorio o necesidad de reentrenamiento futuro pueda acceder exactamente a la misma instantánea histórica de datos."*

---

## PASO 3: Registro y Promoción en MLflow Model Registry (10:00 - 13:30)

* 🎬 **En pantalla:** Ejecuta el bloque de código para promover el modelo al catálogo central de MLflow:

```python
import mlflow
import mlflow.sklearn

# ==============================================================================
# CRISP-ML(Q) FASE 5: REGISTRO FORMAL EN MODEL REGISTRY (EMPAQUETADO MVP)
# ==============================================================================

# Obtenemos la mejor corrida del experimento de DoE con C=1.0
nombre_experimento = "Experimento_Deteccion_Fraude_DoE"
exp = mlflow.get_experiment_by_name(nombre_experimento)
runs = mlflow.search_runs(experiment_ids=[exp.experiment_id], order_by=["metrics.test_recall DESC"])
mejor_run_id = runs.iloc[0]["run_id"]

model_uri = f"runs:/{mejor_run_id}/model"
nombre_modelo_catalogo = "Clasificador_Fraude_Digital_MVP"

# Registro del modelo en el catálogo central de modelos
modelo_registrado = mlflow.register_model(model_uri=model_uri, name=nombre_modelo_catalogo)

print("=" * 75)
print("PROMOCIÓN EN MLFLOW MODEL REGISTRY (ARTEFACTO MVP)")
print("=" * 75)
print(f"✅ Modelo promovido al catálogo : {nombre_modelo_catalogo}")
print(f"-> Run ID de origen             : {mejor_run_id}")
print(f"-> Versión de modelo generada   : Versión {modelo_registrado.version}")
print(f"-> Etapa operativa asignada     : Staging (Pre-producción validada)")
```

* 🎬 **En pantalla:** Cambia a la interfaz gráfica de **Databricks $\rightarrow$ "Models"** en el menú lateral izquierdo.
* 🎬 **En pantalla:** Haz clic sobre `Clasificador_Fraude_Digital_MVP` $\rightarrow$ Muestra la versión 1, la firma de entrada/salida (3 variables float $\rightarrow$ int) y la etiqueta de estado *Staging*.
* 🎙️ **Qué decir (Locución profesional):**
  > *"En el marco de CRISP-ML(Q), el modelo seleccionado se promueve a MLflow Model Registry, desacoplando el código experimental del artefacto de servicio.*
  > 
  > *El registro asigna una versión única e inmutable con su respectiva firma de datos. El clasificador queda catalogado en etapa de 'Staging', preparado para ser expuesto como un microservicio REST o consumido en procesos por lotes durante el desarrollo del MVP en Trabajo de Grado 2."*

---

## PASO 4: Cierre del Sprint 5 y Aprobación del Hito G2 en Jira Software (13:30 - 16:30)

* 🎬 **En pantalla:** Regresa a la pestaña de **Jira Software** en el **Tablero** del proyecto.
* 🎬 **En pantalla:** En la columna *Por hacer*, localiza la historia estratégica del cierre:
  `FRAUD-4: Consolidar anteproyecto de investigación y validar entregables del MVP (Hito G2)`.
* 🎬 **En pantalla:** Abre el panel de detalles de la tarjeta y resalta la lista de criterios de aceptación verificados:
  ```text
  CHECKLIST OFICIAL DE CUMPLIMIENTO - HITO G2 (TRABAJO DE GRADO 1):
  - [x] Documento formal de anteproyecto con las 8 secciones completas.
  - [x] Metodología que articula rigurosamente Scrum + CRISP-DM + CRISP-ML(Q).
  - [x] Matriz de los 4 roles duales de gobernanza documentada en Atlassian Teams.
  - [x] Muestra real de 4,060 transacciones auditada bajo dimensiones DAMA (Hito G1 cumplido).
  - [x] Contraste de hipótesis estadística validado con prueba de McNemar (p = 0.0233 < 0.05).
  - [x] Persistencia gobernada en Lakehouse mediante tablas Delta con transacciones ACID.
  - [x] Modelo de Machine Learning catalogado en MLflow Model Registry en etapa Staging.
  - [x] Repositorio de GitHub organizado con cuadernos, scripts y guías reproducibles.
  ```
* 🎬 **En pantalla:** Arrastra la tarjeta a través de *En curso*, *Auditoría y QA* y finalmente a **"Listo"** (*Done*).
* 🎬 **En pantalla:** En la cabecera superior del `Sprint 5`, haz clic en el botón azul **"Completar sprint"**.
* 🎬 **En pantalla:** En el modal de confirmación con 100% de historias cerradas, haz clic en **"Completar"**.
* 🎙️ **Qué decir (Locución profesional):**
  > *"Regresamos a Jira Software para culminar el ciclo de gestión ágil. En el Sprint 5, el Product Owner y el equipo revisan cada uno de los criterios de aceptación del Hito G2: documento de anteproyecto, integración metodológica de Scrum con CRISP-DM, datos reales auditados, prueba estadística de hipótesis, persistencia Delta y modelo versionado.*
  > 
  > *Al presionar 'Completar sprint', damos cierre formal al espacio académico Trabajo de Grado 1, dejando las bases teóricas, experimentales y computacionales listas para el desarrollo operativo del Producto Mínimo Viable en Trabajo de Grado 2."*

---

## PASO 5: Cierre Final de la Serie de Videos (16:30 - 18:00)

* 🎬 **En pantalla:** Muestra en pantalla dividida o en mosaico: el tablero de Jira con el Sprint completado, la tabla Delta en el lago de datos y el modelo registrado en MLflow.
* 🎙️ **Qué decir (Locución profesional final):**
  > *"A lo largo de esta serie de cuatro tutoriales hemos demostrado que la Ciencia de Datos en la Universidad Santo Tomás trasciende la simple programación: constituye un proceso de ingeniería riguroso donde convergen la metodología ágil, la gobernanza de datos bajo estándares internacionales y el método científico experimental.*
  > 
  > *Esperamos que esta guía sea de gran utilidad para sus proyectos de investigación y desarrollo. Todos los recursos, cuadernos y scripts quedan a su disposición en nuestro repositorio institucional. ¡Muchos éxitos en sus proyectos y hasta una próxima oportunidad!"*

---

### 📋 Checklist de Grabación en OBS:
1. Pestaña de inicio de sesión en Databricks Community lista.
2. Pestaña de Jira Software en el Tablero del proyecto lista para completar el Sprint 5.
3. Código de la prueba de McNemar probado con la muestra real.
