# Databricks notebook source
# MAGIC %md
# MAGIC # 04 · CRISP-DM Fases 5 y 6 · Evaluación, Delta Lake y Model Registry
# MAGIC **Trabajo de Grado 1 · Especialización en Ciencia de Datos · Universidad Santo Tomás, Tunja**
# MAGIC
# MAGIC ## Qué hace este cuaderno
# MAGIC 1. **Fase 5 · Evaluación:** comprueba que el modelo elegido (SVM RBF, `C = 1.0`, `class_weight='balanced'`) funciona también con datos que no vio al entrenar, mediante **validación cruzada estratificada**, y lo compara con una regla tradicional con la **prueba de McNemar**.
# MAGIC 2. **Fase 6 · Despliegue:** guarda los datos en una **tabla Delta** (con historial de versiones) y **registra el modelo** en el catálogo de modelos de Databricks.
# MAGIC
# MAGIC **Hipótesis del Video 3 (α = 0.05):**
# MAGIC * **H0:** el modelo no logra Recall ≥ 91.7 % con Precision ≥ 85 %.
# MAGIC * **H1:** el modelo logra Recall ≥ 91.7 % con Precision ≥ 85 %.

# COMMAND ----------

import numpy as np
import pandas as pd
from scipy.stats import chi2, binomtest
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import recall_score, precision_score, confusion_matrix

COSTO_FN = 1200.0   # fraude no detectado
COSTO_FP = 15.0     # falsa alarma

# El CSV se importó al workspace, en la misma carpeta que este cuaderno
df = pd.read_csv("transacciones_fraude.csv")
X = df[["monto_transaccion", "tiempo_respuesta_ms", "intentos_previos"]]
y = df["es_fraude"]

# El escalador va dentro del pipeline: en cada pliegue se ajusta solo con los datos de entrenamiento
modelo = make_pipeline(StandardScaler(), SVC(C=1.0, kernel="rbf", class_weight="balanced", random_state=42))
print(f"Datos: {len(df):,} transacciones, {int(y.sum())} fraudes ({y.mean()*100:.2f} %)")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Fase 5 · Evaluación · Validación cruzada estratificada
# MAGIC En el Video 3 el modelo se probó con **12 fraudes**: muy pocos para estar seguros. La validación cruzada divide los datos en 5 partes (*pliegues*), cada una con la misma proporción de fraudes. El modelo se entrena con 4 partes y se prueba con la parte restante, y se repite 5 veces. Así **las 4,060 transacciones se usan como prueba**, incluidos los 60 fraudes.

# COMMAND ----------

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
prediccion_cv = cross_val_predict(modelo, X, y, cv=cv)

filas = []
for i, (entrena, prueba) in enumerate(cv.split(X, y), start=1):
    filas.append({
        "Pliegue": i,
        "Fraudes en prueba": int(y.iloc[prueba].sum()),
        "Recall": recall_score(y.iloc[prueba], prediccion_cv[prueba]),
        "Precision": precision_score(y.iloc[prueba], prediccion_cv[prueba]),
    })
tabla_cv = pd.DataFrame(filas)

tn, fp, fn, tp = confusion_matrix(y, prediccion_cv).ravel()
n_fraudes = int(y.sum())

# Intervalo de confianza de Wilson (95 %) para el Recall global: 60 fraudes
z = 1.96
p_hat = tp / n_fraudes
centro = (p_hat + z**2 / (2 * n_fraudes)) / (1 + z**2 / n_fraudes)
margen = z * np.sqrt(p_hat * (1 - p_hat) / n_fraudes + z**2 / (4 * n_fraudes**2)) / (1 + z**2 / n_fraudes)

print("=" * 80)
print("FASE 5 · VALIDACIÓN CRUZADA ESTRATIFICADA (5 PLIEGUES)")
print("=" * 80)
display(tabla_cv)
print(f"-> Recall global    : {tp/n_fraudes*100:.2f} % ({tp} de {n_fraudes} fraudes) | IC 95 % Wilson: [{(centro-margen)*100:.1f} %, {min(centro+margen,1)*100:.1f} %]")
print(f"-> Precision global : {tp/(tp+fp)*100:.2f} % ({fp} falsas alarmas)")
print(f"-> Pérdida total    : ${fn*COSTO_FN + fp*COSTO_FP:,.0f}")
print("-> Decisión         : se rechaza H0 (Recall >= 91.7 % y Precision >= 85 % en todos los pliegues)" if tabla_cv["Recall"].min() >= 0.917 and tabla_cv["Precision"].min() >= 0.85 else "-> Decisión         : no se rechaza H0")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Fase 5 · Evaluación · Prueba de McNemar frente a una regla tradicional
# MAGIC Una regla tradicional marca como sospechosa toda transacción con un monto superior al **límite del IQR** (el mismo que se calculó en el Video 2). La prueba de **McNemar** compara dos clasificadores sobre las **mismas** transacciones y solo cuenta los casos en que **no coinciden**:
# MAGIC * **b:** el modelo acierta y la regla se equivoca.
# MAGIC * **c:** la regla acierta y el modelo se equivoca.
# MAGIC
# MAGIC Si uno de los dos gana casi siempre, la diferencia no es azar. Estadístico con corrección de continuidad: **χ² = (|b − c| − 1)² / (b + c)**, con 1 grado de libertad.

# COMMAND ----------

q1, q3 = X["monto_transaccion"].quantile([0.25, 0.75])
limite_iqr = q3 + 1.5 * (q3 - q1)
prediccion_regla = (X["monto_transaccion"] > limite_iqr).astype(int)

tn_r, fp_r, fn_r, tp_r = confusion_matrix(y, prediccion_regla).ravel()

acierta_modelo = (prediccion_cv == y).values
acierta_regla = (prediccion_regla == y).values
b = int((acierta_modelo & ~acierta_regla).sum())
c = int((~acierta_modelo & acierta_regla).sum())

chi2_estadistico = ((abs(b - c) - 1) ** 2) / (b + c)
p_valor = float(chi2.sf(chi2_estadistico, df=1))

print("=" * 80)
print("FASE 5 · PRUEBA DE McNEMAR: MODELO vs REGLA DEL IQR (4,060 TRANSACCIONES)")
print("=" * 80)
comparacion = pd.DataFrame({
    "Clasificador": ["Regla IQR (monto > límite)", "Modelo SVM (validación cruzada)"],
    "Fraudes detectados": [tp_r, tp],
    "Fraudes omitidos": [fn_r, fn],
    "Falsas alarmas": [fp_r, fp],
    "Pérdida total (USD)": [fn_r * COSTO_FN + fp_r * COSTO_FP, fn * COSTO_FN + fp * COSTO_FP],
})
display(comparacion)
print(f"-> b (modelo acierta, regla falla): {b}")
print(f"-> c (regla acierta, modelo falla): {c}")
print(f"-> Estadístico chi-cuadrado       : {chi2_estadistico:.2f}  (valor crítico 3.84 con α = 0.05)")
print(f"-> Valor p                        : {p_valor:.2e}")
print("-> Decisión: el modelo mejora de forma significativa a la regla tradicional" if p_valor < 0.05 else "-> Decisión: no hay evidencia suficiente de diferencia")
print("-> Cautela : los datos están muy separados; con datos reales de producción se esperan más errores. Hay que monitorear el modelo.")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Fase 6 · Despliegue · Tabla Delta
# MAGIC **Delta Lake** es un formato de tabla que añade a los archivos de datos un **historial de versiones**: cada escritura crea una versión que se puede consultar después (*Time Travel*), y las operaciones son **ACID** (se completan enteras o no se aplican). Guardamos los datos en `workspace.default`, el catálogo gestionado de Databricks Free Edition.

# COMMAND ----------

nombre_tabla = "workspace.default.transacciones_fraude_delta"

(spark.createDataFrame(df)
    .write.format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable(nombre_tabla))

detalle = spark.sql(f"DESCRIBE DETAIL {nombre_tabla}").select("format", "numFiles", "sizeInBytes").first()
filas_tabla = spark.table(nombre_tabla).count()

print("=" * 80)
print("FASE 6 · PERSISTENCIA EN DELTA LAKE")
print("=" * 80)
print(f"-> Tabla      : {nombre_tabla}")
print(f"-> Formato    : {detalle['format']} | archivos: {detalle['numFiles']} | tamaño: {detalle['sizeInBytes']:,} bytes")
print(f"-> Registros  : {filas_tabla:,}")
print("-> Historial de versiones (Time Travel):")
display(spark.sql(f"DESCRIBE HISTORY {nombre_tabla}").select("version", "timestamp", "operation", "operationMetrics"))

# COMMAND ----------

# MAGIC %md
# MAGIC ### Time Travel: consultar una versión anterior
# MAGIC Cada escritura crea una versión nueva. La versión `0` es la primera: se puede leer aunque la tabla cambie después.

# COMMAND ----------

version_0 = spark.sql(f"SELECT COUNT(*) AS registros, SUM(es_fraude) AS fraudes FROM {nombre_tabla} VERSION AS OF 0")
display(version_0)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Fase 6 · Despliegue · Registro del modelo (Model Registry)
# MAGIC Un modelo **registrado** deja de ser un experimento suelto: queda en un catálogo con **nombre, versión numerada, firma de entrada y salida** y un **alias** (`staging` = validado, pendiente de producción) que otros procesos pueden usar sin conocer el código del experimento. Se entrena el modelo final con las 4,060 transacciones y se registra en el catálogo de Unity Catalog.

# COMMAND ----------

import mlflow
import mlflow.sklearn
import mlflow.pyfunc
from mlflow.models import infer_signature
from mlflow.tracking import MlflowClient

mlflow.set_registry_uri("databricks-uc")
usuario = spark.sql("SELECT current_user()").first()[0]
mlflow.set_experiment(f"/Users/{usuario}/Experimento_Deteccion_Fraude_DoE")

nombre_modelo = "workspace.default.clasificador_fraude_digital_mvp"

modelo.fit(X, y)
firma = infer_signature(X, modelo.predict(X))

with mlflow.start_run(run_name="MODELO_FINAL_C_1.0_balanced") as corrida:
    mlflow.log_params({"model_type": "SVC", "C": 1.0, "kernel": "rbf", "class_weight": "balanced", "datos": "4060 transacciones"})
    mlflow.log_metrics({
        "cv_recall_global": tp / n_fraudes,
        "cv_precision_global": tp / (tp + fp),
        "cv_costo_total_usd": float(fn * COSTO_FN + fp * COSTO_FP),
        "mcnemar_p_valor": p_valor,
    })
    info = mlflow.sklearn.log_model(modelo, name="model", signature=firma, registered_model_name=nombre_modelo)

version_modelo = info.registered_model_version
MlflowClient().set_registered_model_alias(nombre_modelo, "staging", version_modelo)

print("=" * 80)
print("FASE 6 · MODELO REGISTRADO EN UNITY CATALOG")
print("=" * 80)
print(f"-> Modelo   : {nombre_modelo}")
print(f"-> Versión  : {version_modelo}")
print(f"-> Alias    : staging (validado, pendiente de producción)")
print(f"-> Run de origen: {corrida.info.run_id}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Usar el modelo registrado
# MAGIC Se carga por **nombre y alias**, sin necesidad del código de entrenamiento, y se predice sobre transacciones nuevas.

# COMMAND ----------

modelo_cargado = mlflow.pyfunc.load_model(f"models:/{nombre_modelo}@staging")
muestra = pd.concat([df[df["es_fraude"] == 1].head(3), df[df["es_fraude"] == 0].head(3)])
resultado = muestra.copy()
resultado["prediccion"] = modelo_cargado.predict(muestra[["monto_transaccion", "tiempo_respuesta_ms", "intentos_previos"]])
display(resultado)
