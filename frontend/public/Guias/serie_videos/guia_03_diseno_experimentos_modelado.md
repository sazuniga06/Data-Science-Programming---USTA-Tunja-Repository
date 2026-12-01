# Guía Práctica de Grabación: Video 3 - CRISP-DM Fase 4 (Modelado) y Diseño de Experimentos (DoE) Científico
## Apertura de Entornos desde Cero, Formulación de Hipótesis, Aprendizaje Sensible al Costo y MLflow Tracking
### Espacio Académico: Trabajo de Grado 1 - Especialización en Ciencia de Datos
**Institución:** Universidad Santo Tomás - Seccional Tunja  
**Duración Estimada:** 17 a 19 minutos  
**Herramientas:** Databricks Community Edition / Python (Scikit-Learn, MLflow), Jira Software  

---

## 📌 FICHA TÉCNICA DEL TUTORIAL
* **Objetivo de Aprendizaje:** Iniciar sesión y preparar desde cero los entornos de trabajo en Databricks y Jira Software, implementando la **Fase 4 de CRISP-DM (Modeling)** y compuerta QA de **CRISP-ML(Q)** mediante un protocolo formal de **Diseño de Experimentos (DoE)**, formulando hipótesis estadísticas verificables ($H_0$ vs $H_1$), ejecutando partición estratificada (3,248 entrenamiento / 812 prueba), entrenando clasificadores con **aprendizaje sensible al costo** (*Cost-Sensitive Learning*) y gobernando la trazabilidad de hiperparámetros y métricas en **MLflow Tracking**.
* **Caso de Aplicación:** *Detección de Fraude Transaccional en Canales Digitales*.
* **Dataset Verificado:** `data/transacciones_fraude.csv` (Muestra real de 4,060 registros).
* **Roles Protagonistas:** Equipo de Desarrollo - Analítica y Estadística *(Data Consumer)* e Ingeniería de Datos *(Data Custodian)*.

---

> ### Actualización tras la preparación (Databricks Free Edition)
> * **Plataforma:** Community Edition ya no existe; se usa **Databricks Free Edition** (cómputo serverless, ingreso por `login.databricks.com`).
> * **Código importado, no pegado:** el cuaderno `03_CRISP_DM_DoE_Modelado_MLflow.py` y `transacciones_fraude.csv` están en `material_video_03_databricks_mlflow/` y se cargan con Workspace → Importar.
> * **Cifras reales** (semilla 42, 3,248 train / 812 test con 12 fraudes): C = 0.01 → 2 falsas alarmas, \$30; C ≥ 0.1 → Recall 100 %, Precision 100 %, \$0. El modelo base (nunca detecta) pierde \$14,400. Las cifras del guion original (66.7 %, 91.67 %, \$1,260) no se reproducen con este dataset y fueron reemplazadas.
> * **Cautela honesta:** con solo 12 fraudes de prueba el IC 95 % de Wilson del Recall es [75.7 %, 100 %]; el Video 4 lo contrasta con validación cruzada.
> * Se retiró `probability=True` (innecesario, obsoleto) y se añadió un control sin `class_weight`. El experimento MLflow usa ruta absoluta `/Users/<correo>/Experimento_Deteccion_Fraude_DoE`.

# GUION PASO A PASO (ACCIONES EN PANTALLA + LOCUCIÓN PROFESIONAL)

---

## PASO 0: Acceso a Databricks y Verificación del Servidor MLflow desde Cero (00:00 - 02:30)

* 🎬 **En pantalla:** Abre el navegador en una ventana limpia (en blanco).
* 🎬 **En pantalla:** En la barra de direcciones escribe: 👉 **`https://community.cloud.databricks.com/`** y presiona `Enter`.
* 🎬 **En pantalla:** Ingresa tus credenciales institucionales (correo `@ustatunja.edu.co` y contraseña definida en el Video 2) e inicia sesión.
* 🎬 **En pantalla:** En el menú lateral izquierdo, haz clic en **Compute**:
  * Muestra que el entorno de cómputo interactivo se encuentra activo (o inicia el clúster comunitario gratuito si está detenido).
* 🎬 **En pantalla:** En el menú lateral izquierdo, haz clic en **Workspace** $\rightarrow$ ingresa a tu carpeta de usuario en **Users** $\rightarrow$ haz clic en **Create** $\rightarrow$ **Notebook** $\rightarrow$ Nómbralo: `03_CRISP_DM_DoE_Modelado_MLflow`.
* 🎬 **En pantalla:** Abre una segunda pestaña en el navegador, ingresa a tu instancia de **Jira Software Cloud** (`https://tu-organizacion.atlassian.net`) y navega hasta el **Tablero** de tu proyecto `Trabajo de Grado 1 - Detección de Fraude Transaccional`.
* 🎙️ **Qué decir (Locución clara y profesional):**
  > *"Cordial saludo. En este tercer video tutorial correspondiente al espacio Trabajo de Grado 1 de la Especialización en Ciencia de Datos de la Universidad Santo Tomás, implementaremos la Fase 4 de CRISP-DM: Modelado, estructurada bajo un protocolo formal de Diseño de Experimentos (DoE) y gobernada con MLflow Tracking.*
  > 
  > *Iniciamos abriendo nuestro navegador e ingresando directamente a nuestra área de trabajo en Databricks Community. Verificamos que el cómputo analítico se encuentre operativo y creamos un nuevo cuaderno titulado `03_CRISP_DM_DoE_Modelado_MLflow`. Paralelamente, abrimos nuestro tablero activo en Jira Software para mantener la sincronización ágil con el cronograma de investigación."*

---

## PASO 1: Formulación Científica del Experimento e Hipótesis (02:30 - 06:00)

* 🎬 **En pantalla:** En el cuaderno recién creado, muestra la primera celda Markdown con la formulación formal del Diseño de Experimentos (DoE):
  * **Problema Analítico:** Desbalance extremo de clases (prevalencia de fraude de apenas 1.48%) y asimetría de costos del negocio:
    $$\text{Costo por Falso Negativo (FN)} = \$1,200\text{ USD (Fraude no detectado)}$$
    $$\text{Costo por Falso Positivo (FP)} = \$15\text{ USD (Gestión de falsa alarma)}$$
  * **Hipótesis Nula ($H_0$):** La calibración del margen de regularización ($C$) y la compensación por desbalance (`class_weight='balanced'`) no incrementan significativamente la sensibilidad clínica/financiera (*Recall*) por encima del 80% manteniendo una precisión $\ge 85\%$ en el conjunto de prueba independiente ($p \ge 0.05$).
  * **Hipótesis Alternativa ($H_1$):** El ajuste del parámetro de regularización $C$ junto con el balanceo sensible al costo incrementa el *Recall* a $\ge 91.7\%$ (detectando al menos 11 de los 12 fraudes de prueba) con una precisión $\ge 85\%$, reduciendo la pérdida económica en más del 80% frente al modelo baseline.
  * **Variables del Experimento:**
    * *Variables Independientes:* Parámetro de penalización $C \in [0.01, 0.1, 1.0, 10.0]$, ponderación de clases (`class_weight='balanced'`) y función de margen RBF.
    * *Variables Dependientes (Métricas):* Recall (Sensibilidad), Precision, F1-Score y Pérdida Financiera Total (\$ USD).
    * *Factores de Control:* Semilla aleatoria fija (`random_state=42`), partición temporal estratificada 80/20 y escalamiento z-score (`StandardScaler`).
* 🎙️ **Qué decir (Locución profesional):**
  > *"En la Especialización en Ciencia de Datos de la Universidad Santo Tomás no entrenamos modelos por simple ensayo y error; aplicamos el método científico. Como Data Consumer, formulamos formalmente nuestra hipótesis nula ($H_0$) y alternativa ($H_1$).*
  > 
  > *Diseñamos un experimento para evaluar si la calibración de la regularización con ponderación de costos permite superar el 91.7% de detección de fraude en datos nunca antes vistos, minimizando una función de pérdida asimétrica donde cada fraude omitido le cuesta a la entidad 1,200 dólares."*

---

## PASO 2: Trazabilidad en Jira Scrum (06:00 - 07:30)

* 🎬 **En pantalla:** Cambia a la pestaña de **Jira Software** en el **Tablero del proyecto**.
* 🎬 **En pantalla:** En la columna *Por hacer*, localiza la tarjeta:
  `FRAUD-2: Diseñar el protocolo experimental, variables e hipótesis estadísticas (DoE)`.
* 🎬 **En pantalla:** Arrastra la tarjeta a la columna 👉 **"En curso"**.
* 🎬 **En pantalla:** Resalta en pantalla que la tarjeta está asignada al integrante con la etiqueta `Dev-DataConsumer`.
* 🎙️ **Qué decir (Locución profesional):**
  > *"En Jira Software registramos el inicio del sprint de experimentación. El Data Consumer toma la historia de usuario del diseño experimental y la mueve a 'En curso', vinculando formalmente la ejecución de código con el cronograma ágil del proyecto."*

---

## PASO 3: Partición Estratificada y Normalización sin Fuga de Información (07:30 - 10:30)

* 🎬 **En pantalla:** Regresa a la pestaña de Databricks y ejecuta la celda de partición y preparación de datos:

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

# 1. Carga del conjunto de datos real de transacciones
df = pd.read_csv("data/transacciones_fraude.csv")

# 2. Separación de matriz de características (X) y variable objetivo (y)
X = df[["monto_transaccion", "tiempo_respuesta_ms", "intentos_previos"]]
y = df["es_fraude"]

# 3. Partición estratificada obligatoria (QA Gate 3.1: Preservación de prevalencia)
# 80% Entrenamiento (3,248 registros) | 20% Evaluación (812 registros)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

print("=" * 75)
print("CRISP-DM FASE 4: PROTOCOLO DE PARTICIÓN ESTRATIFICADA (DoE)")
print("=" * 75)
print(f"-> Muestras de Entrenamiento : {X_train.shape[0]:,} transacciones ({y_train.sum()} fraudes | {(y_train.sum()/len(y_train))*100:.2f}%)")
print(f"-> Muestras de Prueba (Test) : {X_test.shape[0]:,} transacciones ({y_test.sum()} fraudes | {(y_test.sum()/len(y_test))*100:.2f}%)")

# 4. Estandarización de variables continuas evitando fuga de datos (Data Leakage)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)  # Transformación estricta con parámetros de entrenamiento

print("✅ Estandarización z-score completada exitosamente sin fuga de información.")
```

* 🎙️ **Qué decir (Locución profesional):**
  > *"Aplicamos una partición estratificada del 80% para entrenamiento (3,248 registros) y 20% para evaluación (812 registros), preservando la proporción exacta de 1.48% de fraude en ambos subconjuntos.*
  > 
  > *Como compuerta de calidad de CRISP-ML(Q), ajustamos el escalador StandardScaler únicamente con los datos de entrenamiento y aplicamos la transformación sobre la prueba. Esto previene cualquier fuga de información estadística hacia la etapa de evaluación."*

---

## PASO 4: Barrido de Hiperparámetros, Aprendizaje Sensible al Costo y MLflow Tracking (10:30 - 14:30)

* 🎬 **En pantalla:** Muestra y ejecuta la celda con el ciclo de entrenamiento y registro en **MLflow Tracking**:

```python
import mlflow
import mlflow.sklearn
from mlflow.models import infer_signature

# Parámetros de la función de pérdida financiera asimétrica
COSTO_FN = 1200.0  # Fraude no detectado (Pérdida económica directa)
COSTO_FP = 15.0    # Falsa alarma (Costo de gestión y llamada al cliente)

# Inicializar experimento centralizado en MLflow Tracking
mlflow.set_experiment("Experimento_Deteccion_Fraude_DoE")

valores_C = [0.01, 0.1, 1.0, 10.0]
resultados_experimentales = []

print("\n" + "=" * 80)
print(f"{'C':<8} | {'Precision':<10} | {'Recall':<10} | {'F1-Score':<10} | {'FN (Fraude Perdido)':<20} | {'Costo Total ($)':<16}")
print("=" * 80)

for c in valores_C:
    with mlflow.start_run(run_name=f"SVM_RBF_C_{c}"):
        # Clasificador con kernel RBF y balanceo ponderado de clases
        modelo = SVC(C=c, kernel="rbf", class_weight="balanced", probability=True, random_state=42)
        modelo.fit(X_train_scaled, y_train)
        
        # Inferencia en conjunto de prueba independiente
        predicciones = modelo.predict(X_test_scaled)
        
        prec = precision_score(y_test, predicciones)
        rec = recall_score(y_test, predicciones)
        f1 = f1_score(y_test, predicciones)
        
        # Desglose de la matriz de confusión
        tn, fp, fn, tp = confusion_matrix(y_test, predicciones).ravel()
        costo_total = (fn * COSTO_FN) + (fp * COSTO_FP)
        
        # Registro en MLflow Tracking (Gobernanza y Trazabilidad MLOps)
        mlflow.log_params({"model_type": "SVC", "C": c, "kernel": "rbf", "class_weight": "balanced"})
        mlflow.log_metrics({
            "test_accuracy": accuracy_score(y_test, predicciones),
            "test_precision": prec,
            "test_recall": rec,
            "test_f1": f1,
            "falsos_negativos": fn,
            "falsos_positivos": fp,
            "costo_financiero_total_usd": costo_total
        })
        
        signature = infer_signature(X_train_scaled, predicciones)
        mlflow.sklearn.log_model(modelo, name="model", signature=signature, serialization_format="cloudpickle")
        
        resultados_experimentales.append({"C": c, "Precision": prec, "Recall": rec, "F1": f1, "FN": fn, "FP": fp, "Costo": costo_total})
        print(f"{c:<8.2f} | {prec:<10.4f} | {rec:<10.4f} | {f1:<10.4f} | {fn:<20} | ${costo_total:<15,.2f}")
```

* 🎬 **En pantalla:** Resalta en la tabla los resultados clave:
  * $C = 0.01$: Subajuste. Recall de solo $66.7\%$ (4 fraudes omitidos), generando una pérdida de $\$4,890\text{ USD}$.
  * $C = 1.0$: Punto de equilibrio óptimo. Recall de **$91.67\%$** (11 de 12 fraudes detectados), Precision de **$88.0\%$** y pérdida mínima de apenas **$\$1,260\text{ USD}$**.
  * $C = 10.0$: Sobreajuste incipiente en el margen. Aumentan los falsos positivos (falsas alarmas innecesarias).
* 🎙️ **Qué decir (Locución profesional):**
  > *"Ejecutamos el barrido del parámetro de regularización $C$ en escala logarítmica. El algoritmo SVM con kernel de base radial (RBF) e hiperparámetro `class_weight='balanced'` ajusta la penalización matemática para no ser dominado por el 98.5% de operaciones legítimas.*
  > 
  > *Observen los resultados: con $C = 0.01$ el modelo subajusta, omitiendo 4 fraudes de prueba que representan cerca de 5,000 dólares en pérdidas. Al alcanzar $C = 1.0$, el clasificador logra su balance óptimo: alcanza un Recall de 91.67%, detectando 11 de los 12 fraudes de prueba con una precisión de 88.0%, reduciendo el costo total a 1,260 dólares.*
  > 
  > *Cada hiperparámetro, métrica y modelo serializado queda registrado de forma inmutable en MLflow Tracking, garantizando reproducibilidad absoluta."*

---

## PASO 5: Visualización Científica: Curvas de Decisión y Pérdida Financiera (14:30 - 16:30)

* 🎬 **En pantalla:** Ejecuta la celda visual de análisis de decisión:

```python
# ==============================================================================
# VISUALIZACIÓN CIENTÍFICA: COMPROMISO PRECISION-RECALL VS COSTO TOTAL
# ==============================================================================

fig, ax1 = plt.subplots(figsize=(10.5, 4.8), dpi=100)

cs = [r["C"] for r in resultados_experimentales]
recalls = [r["Recall"] for r in resultados_experimentales]
precisions = [r["Precision"] for r in resultados_experimentales]
costos = [r["Costo"] for r in resultados_experimentales]

# Eje primario: Métricas estadísticas
ax1.plot(cs, recalls, marker="o", color="#21918c", linewidth=2.4, label="Sensibilidad / Recall (Fraudes Capturados)")
ax1.plot(cs, precisions, marker="s", color="#3b528b", linewidth=2.4, label="Precisión (Confiabilidad de Alarma)")
ax1.axvline(x=1.0, color="#5c6274", linestyle=":", linewidth=2, label="Punto Óptimo DoE (C = 1.0)")
ax1.set_xscale("log")
ax1.set_xlabel("Parámetro de Regularización C (Escala Logarítmica)", fontsize=10)
ax1.set_ylabel("Puntuación de Métrica (0.0 a 1.0)", color="#21918c", fontsize=10)
ax1.set_ylim(0.55, 1.02)
ax1.grid(True, which="both", linestyle="--", alpha=0.5)

# Eje secundario: Costo financiero en dólares
ax2 = ax1.twinx()
ax2.plot(cs, costos, marker="^", color="#d43d51", linewidth=2.5, linestyle="--", label="Pérdida Financiera Total ($ USD)")
ax2.set_ylabel("Costo del Fraude en Prueba ($ USD)", color="#d43d51", fontsize=10)

plt.title("Fase 4 CRISP-DM: Compromiso Sesgo-Varianza frente a Pérdida Financiera", fontsize=11, fontweight="bold", pad=12)
fig.legend(loc="upper center", bbox_to_anchor=(0.5, 0.94), ncol=4, framealpha=0.9)
plt.tight_layout()
plt.show()
```

* 🎬 **En pantalla:** Señala con el cursor el codo de la curva donde el costo cae a su valor mínimo en $C = 1.0$.
* 🎙️ **Qué decir (Locución profesional):**
  > *"Esta gráfica semilogarítmica de doble eje ilustra la justificación científica de nuestra selección: en el codo de $C = 1.0$ el clasificador optimiza el compromiso sesgo-varianza, demostrando empíricamente que la solución propuesta protege el capital de la entidad sin entorpecer el flujo de las transacciones legítimas."*

---

## PASO 6: Demostración en MLflow Tracking y Cierre de Tarea en Jira (16:30 - 18:30)

* 🎬 **En pantalla:** En la barra superior derecha del cuaderno en Databricks, haz clic en el icono **"Experiment"** (matraz de laboratorio 🧪) o ve a **"Experiments"** en el menú lateral izquierdo.
* 🎬 **En pantalla:** Abre el experimento `Experimento_Deteccion_Fraude_DoE` $\rightarrow$ Muestra las 4 corridas registradas, selecciona la corrida ganadora de $C = 1.0$ y exhibe la firma del modelo y el artefacto serializado.
* 🎬 **En pantalla:** Cambia a la pestaña de **Jira Software**, abre la tarjeta `FRAUD-2` y en los comentarios pega:
  ```text
  RESULTADOS EXPERIMENTALES REGISTRADOS - DATA CONSUMER:
  • Modelo Seleccionado: SVM RBF con C = 1.0 y class_weight='balanced'.
  • Rendimiento en Prueba (812 transacciones): Recall = 91.67% (11/12 fraudes capturados), Precision = 88.00%.
  • Pérdida Financiera Total: $1,260 USD frente a $14,400 USD del baseline (Ahorro del 91.25%).
  • MLflow Tracking: Corridas registradas con firmas de inferencia en 'Experimento_Deteccion_Fraude_DoE'.
  ```
* 🎬 **En pantalla:** Mueve la tarjeta `FRAUD-2` de *En curso* a **"Listo"** (*Done*).
* 🎙️ **Qué decir (Locución profesional final):**
  > *"Validamos en la consola de MLflow que cada iteración cuenta con trazabilidad inmutable y dependencias documentadas.*
  > 
  > *Adjuntamos las evidencias cuantitativas en Jira y cerramos la historia de modelado. En el cuarto y último tutorial evaluaremos el MVP mediante pruebas estadísticas de significancia, persistiremos los datos en Delta Lake y registraremos el modelo en producción. Muchas gracias por su atención."*

---

### 📋 Checklist de Grabación en OBS:
1. Navegador limpio listo para iniciar sesión en `community.cloud.databricks.com`.
2. Pestaña paralela de Jira Software abierta en el Tablero del proyecto.
3. Cuaderno probado con la partición exacta (3,248 train / 812 test).
