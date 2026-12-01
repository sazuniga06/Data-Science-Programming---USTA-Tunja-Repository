# Guía Práctica de Grabación: Video 1 - Gestión de Proyectos en Jira Software
## Inscripción desde Cero, Metodología Ágil (Scrum + Kanban), Gobernanza y 4 Roles Oficiales
### Espacio Académico: Trabajo de Grado 1 - Especialización en Ciencia de Datos
**Institución:** Universidad Santo Tomás - Seccional Tunja  
**Duración Estimada:** 17 a 19 minutos  
**Herramientas:** Jira Software Cloud (Atlassian), Navegador Web  

---

## 📌 FICHA TÉCNICA DEL TUTORIAL
* **Objetivo de Aprendizaje:** Registrarse desde cero y de forma 100% gratuita en Atlassian Jira Cloud, crear un proyecto ágil que articule el marco **Scrum** (gestión de sprints e hitos académicos G1 y G2) con el paradigma **Kanban** (control de flujo y compuertas de Quality Assurance - QA con límites WIP), formalizando la matriz oficial de los **4 roles duales de gobernanza** exigidos por la Universidad Santo Tomás.
* **Caso de Aplicación:** *Sistema Inteligente de Detección Temprana de Fraude Transaccional en Canales Digitales*.
* **Marco Metodológico:** Integración curricular de **Scrum + CRISP-DM / CRISP-ML(Q) + DAMA DMBOK**.

---

# GUION PASO A PASO (ACCIONES EN PANTALLA + LOCUCIÓN PROFESIONAL)

---

## PASO 0: Inscripción y Registro Gratuito en Jira Cloud desde Cero (00:00 - 03:30)

* ⚠️ **Probado en la grabación final:** el video empieza con la **sesión de Atlassian cerrada** (`id.atlassian.com/logout`), para que se vea el ingreso real. Al elegir "Continuar con Microsoft", Microsoft pide aprobar un número en la app Authenticator: eso lo hace el autor en su celular. Tras el ingreso, Atlassian ofrece el sitio nuevo y, al terminar, abre un asistente de plantillas que **se omite** (ver Paso 1). Los textos para pegar están listos en la carpeta `material_video_01_jira/` (roles, 4 descripciones, retrospectiva y meta del sprint): se copian con el portapapeles, no se escriben a mano.
* 🎬 **En pantalla:** Abre el navegador en una ventana limpia (en blanco).
* 🎬 **En pantalla:** En la barra de direcciones escribe: 👉 **`https://www.atlassian.com/es/software/jira`** y presiona `Enter`.
* 🎬 **En pantalla:** En la página principal de Jira, haz clic en el botón azul destacado: **"Obtener gratis"** (*Get it free*).
  * *Plan B si el botón cambió de nombre o de lugar:* usa **"Probar gratis"** / **"Comenzar"**, o entra directo a `https://www.atlassian.com/software/jira/free`.
* 🎬 **En pantalla:** En la pantalla de selección de productos:
  * Asegúrate de que esté marcado **Jira** (con el plan gratuito para hasta 10 usuarios).
  * Si aparece sugerido Confluence u otro complemento, desmárcalo para mantener el espacio de trabajo enfocado exclusivamente en Jira Software.
  * Haz clic en el botón azul **"Siguiente"** (*Next*).
* 🎬 **En pantalla:** En la pantalla de inicio de sesión / registro:
  * Escribe tu correo institucional de la Universidad Santo Tomás (`@ustatunja.edu.co`) y haz clic en **"Continuar"**. Como esa cuenta es de Microsoft, Atlassian te llevará a **"Continuar con Microsoft"**: selecciona la cuenta institucional (la opción "Continuar con Google" solo sirve si usas un correo de Google).
  * Completa la autenticación (contraseña y verificación en dos pasos, si las pide). ⚠️ **Nunca muestres contraseñas ni códigos en pantalla:** deja este tramo para que lo hagas tú en persona y recórtalo en edición.
  * Si Atlassian indica que ese correo ya tiene un sitio, elige la opción de **crear un sitio nuevo** en lugar de entrar al existente (el guion exige empezar desde cero). Si no lo permite, usa otro correo.
* 🎬 **En pantalla:** En la pantalla *"Asigna un nombre a tu sitio"*:
  * Escribe un subdominio único para el equipo, por ejemplo:  
    👉 `tg1-fraude-cienciadatos.atlassian.net` (o el nombre que esté disponible en verde). **Anota el subdominio final:** lo necesitas luego para entrar al tablero en el Video 2.
  * Haz clic en el botón azul **"Aceptar y continuar"** (o *"Crear tu sitio"*).
* 🎬 **En pantalla:** Observa la barra de progreso mientras Atlassian aprovisiona el espacio de trabajo en la nube (toma entre 20 y 30 segundos).
* 🎬 **En pantalla:** Si Atlassian muestra encuestas iniciales de configuración (*"¿Qué tipo de trabajo haces?"*, *"¿Cuál es tu rol?"*), haz clic en el enlace inferior **"Omitir"** (*Skip*) para acceder de inmediato al entorno limpio de administración.
* 🎙️ **Qué decir (Locución clara y profesional):**
  > *"Cordial saludo. En este primer video tutorial correspondiente al espacio académico Trabajo de Grado 1 de la Especialización en Ciencia de Datos de la Universidad Santo Tomás, iniciaremos completamente desde cero con el registro e implementación de Jira Software como plataforma centralizada de gestión ágil y gobernanza.*
  > 
  > *Iniciamos en el portal oficial de Atlassian en `atlassian.com/es/software/jira`. Seleccionamos la versión gratuita de Jira Cloud, nos autenticamos con nuestras credenciales institucionales y definimos el subdominio de nuestro sitio web. Al completar la activación, Atlassian aprovisiona de forma inmediata y sin requerir tarjetas bancarias un espacio de trabajo en la nube con capacidad completa para metodologías ágiles."*

---

## PASO 1: Creación del Proyecto Scrum Gestionado por el Equipo (03:30 - 05:30)

* ⚠️ **Probado en la grabación:** al terminar el registro, Jira crea solo un proyecto de ejemplo con clave `SCRUM` y dos tareas de muestra. **No lo uses** (las historias quedarían `SCRUM-3`...). Muévelo a la papelera y bórralo desde *Configuración → Espacios → Papelera* (si no, su nombre queda ocupado), o créalo con otro nombre. Si ves el asistente inicial de plantillas, elige **Scrum** y sigue; el proyecto bueno se crea a continuación.
* 🎬 **En pantalla:** En la barra lateral izquierda, junto a **"Espacio"**, haz clic en el **"+"** (en algunas versiones: menú **"Proyectos"** $\rightarrow$ **"Crear proyecto"**).
* 🎬 **En pantalla:** En la galería de plantillas, haz clic sobre la tarjeta **"Scrum"** y luego en el botón azul **"Usar plantilla"**.
* 🎬 **En pantalla:** En el desplegable *"Cómo se gestiona tu espacio"*, selecciona 👉 **"Gestionados por el equipo"** (*Team-managed*).
* 🎬 **En pantalla:** Diligencia el formulario básico de creación:
  * **Nombre del proyecto:** `Trabajo de Grado 1 - Detección de Fraude Transaccional`
  * **Clave del proyecto:** `FRAUD` (o `TG1`)
  * **Acceso:** Privado o Abierto.
* 🎬 **En pantalla:** Haz clic en **"Siguiente"** en los pasos del asistente (dejando **"Empezar con actividades de ejemplo" desactivado**; en el paso de invitaciones, **"Lo haré luego"**) y termina con **"Completado"**. Jira inicializa el tablero y el backlog del proyecto.
  * ⚠️ **Usa exactamente la clave `FRAUD`** y no crees incidencias de ejemplo: así las historias del Paso 4 quedan numeradas `FRAUD-1` a `FRAUD-4` en ese orden (el Video 2 depende de `FRAUD-3`). Si Jira generó incidencias de ejemplo, elimínalas **antes** de crear las historias.
* 🎙️ **Qué decir (Locución profesional):**
  > *"Una vez dentro de nuestro sitio de Jira, creamos el proyecto seleccionando la plantilla oficial Scrum gestionada por el equipo.*
  > 
  > *Este modelo es el recomendado para Trabajo de Grado 1, ya que proporciona autonomía total para organizar la investigación en ciclos semanales o sprints, configurar compuertas de calidad y mantener una clave nemotécnica como 'FRAUD' que identificará de forma unívoca cada requerimiento analítico."*

---

## PASO 2: Creación del Equipo en Atlassian Teams y los 4 Roles Oficiales (05:30 - 09:00)

* 🎬 **En pantalla:** En la barra lateral izquierda de Jira, haz clic en **"Equipos"** (se abre *Atlassian Teams* en una pestaña nueva: ábrelo en la misma pestaña para que quede en pantalla) $\rightarrow$ **"Crear un equipo"**.
* 🎬 **En pantalla:** En el panel que se abre:
  * **Nombre del equipo:** `Equipo 3 - Especialización Ciencia de Datos`
* 🎬 **En pantalla:** Haz clic en el botón azul **"Crear"**.
* 🎬 **En pantalla:** En la página de perfil del equipo que se abre, busca la sección central **"Lo que hacemos"** (*About*) y haz clic en el enlace interactivo:
  👉 **"Comparte lo que hace tu equipo"**.
* ⚠️ **Límite probado:** el campo *"Lo que hacemos"* admite **máximo 360 caracteres**; la matriz completa de abajo no cabe. En pantalla pega la **versión corta** (justo debajo de la matriz) y deja la matriz completa como documento de referencia del equipo (por ejemplo, en la descripción de `FRAUD-1` o en un anexo).
* 🎬 **En pantalla:** En el editor de texto, pega la **versión corta** de los **4 roles duales de gobernanza** (Scrum + DAMA DMBOK). Matriz completa de referencia: ⚠️ **antes de usarla, reemplaza `[Nombre Integrante 2]`, `[Nombre Integrante 3]` y `[Nombre Integrante 4]` por los nombres reales** (o elimina los roles que no apliquen según la nota para equipos de 3):

```text
ROLES DUALES DE GOBERNANZA - TRABAJO DE GRADO 1:

1. Responsable del Producto (Product Owner) / Data Owner (Responsable Estratégico):
   - Integrante: Santiago Alejandro Zuñiga Melo
   - Funciones: Define el propósito y valor de negocio del proyecto. Prioriza el Backlog. Lidera el problema, justificación y valida la titularidad y autorización de fuentes de datos reales (Hito G1).

2. Scrum Master y Gestor de Entregas / Data Steward (Responsable Operativo):
   - Integrante: [Nombre Integrante 2]
   - Funciones: Facilita las ceremonias ágiles (Planning, Daily, Review, Retrospectiva). Custodia la calidad de los datos y el diccionario de metadatos. Lidera el acta de constitución y el cronograma.

3. Equipo de Desarrollo: Ingeniería de Datos / Data Custodian (Responsable Técnico):
   - Integrante: [Nombre Integrante 3]
   - Funciones: Administra el repositorio en GitHub, accesos y almacenamiento seguro (Delta Lake / Nube). Diseña la arquitectura técnica de datos y asegura transacciones ACID.

4. Equipo de Desarrollo: Analítica y Estadística / Data Consumer (Usuario del Dato):
   - Integrante: [Nombre Integrante 4]
   - Funciones: Lidera el diseño del experimento (DoE), análisis exploratorio (EDA), formulación de hipótesis estadísticas (H0 y H1), entrenamiento de modelos y métricas de evaluación del MVP.

Nota institucional para equipos de 3 integrantes: El Product Owner asume también el rol de Data Consumer y el Scrum Master apoya la analítica estadística.
```

**Versión corta (≤ 360 caracteres) usada en la grabación** (reemplace los corchetes con los datos de su equipo):

```text
ROLES DUALES TG1: 1) Product Owner / Data Owner: Santiago Zuñiga. 2) Scrum Master / Data Steward: [Integrante 2]. 3) Ing. de Datos / Data Custodian: [Integrante 3]. 4) Analítica / Data Consumer: Santiago Zuñiga.
```

* 🎬 **En pantalla:** Haz clic en el botón azul **"Guardar"**.
* 🎬 **En pantalla:** En la columna lateral derecha del equipo, en la sección **"Enlaces al equipo"**, haz clic en **"Añadir un espacio de Jira"** $\rightarrow$ selecciona el proyecto `Trabajo de Grado 1 - Detección de Fraude Transaccional` $\rightarrow$ Clic en **Añadir**.
* 🎬 **En pantalla:** En la esquina superior derecha, haz clic en **"Añadir personas"** $\rightarrow$ ingresa el correo institucional del docente tutor y de los compañeros del equipo $\rightarrow$ Clic en **Añadir**.
  * ⚠️ Esto **envía invitaciones reales por correo**. Confirma antes con el docente tutor y los compañeros, o haz este paso solo con quienes ya estén avisados.
  * *Nota de interfaz:* Atlassian cambia seguido los nombres de Equipos ("Lo que hacemos", "Enlaces al equipo", "Añadir un espacio de Jira"). Si alguno no aparece, busca la opción equivalente ("Acerca de", "Añadir enlace" o "Trabajo del equipo") y conserva el resultado: roles documentados, proyecto vinculado y personas añadidas.
* 🎙️ **Qué decir (Locución profesional):**
  > *"En Ciencia de Datos la metodología ágil debe converger formalmente con la gobernanza de información. Siguiendo las directrices de la Universidad Santo Tomás, cada miembro asume una responsabilidad dual: un rol ágil en Scrum y un cargo formal de datos bajo el marco DAMA DMBOK.*
  > 
  > *Documentamos en el perfil institucional del equipo los cuatro roles: el Product Owner actúa como Data Owner definiendo el valor del negocio; el Scrum Master opera como Data Steward custodiando la calidad y metadatos; el Ingeniero de Datos asume el rol de Data Custodian sobre la infraestructura y repositorios; y el Científico de Datos lidera como Data Consumer el diseño experimental.*
  > 
  > *Vinculamos el equipo a nuestro espacio de Jira e invitamos al docente tutor, garantizando la auditoría de aportes individuales."*

---

## PASO 3: Configuración del Flujo Kanban con Límite WIP para Quality Assurance (09:00 - 11:30)

* 🎬 **En pantalla:** Regresa a la vista principal del proyecto haciendo clic en el nombre del proyecto en la barra superior.
* 🎬 **En pantalla:** En el menú lateral izquierdo, haz clic en **"Tablero"** (*Board*).
* 🎬 **En pantalla:** Observa las columnas por defecto: *Por hacer*, *En curso* y *Listo*.
  * ⚠️ **Orden de grabación:** en un proyecto Scrum gestionado por el equipo, el tablero solo se muestra con un sprint activo. Si ves el mensaje de "no hay sprint activo", **graba primero el Paso 4 y el inicio del sprint (primera parte del Paso 5) y luego este Paso 3**, o configura las columnas después de iniciar el Sprint 1. En edición puedes montar el video en el orden del guion.
* 🎬 **En pantalla:** Para incorporar la compuerta de calidad de **CRISP-ML(Q)**, ubica el cursor al extremo derecho de las columnas y haz clic en el botón **"+"** (Añadir columna / *Añadir un estado*).
* 🎬 **En pantalla:** En *"Nombre del estado"* escribe 👉 **`Auditoría y QA (Data Steward)`**, elige **"Crear estado..."**, deja la categoría **"En curso"** y pulsa **"Enviar"**.
* 🎬 **En pantalla:** Arrastra la cabecera de la columna (queda al final) para posicionarla entre *En curso* y *Listo*.
* 🎬 **En pantalla:** En la cabecera de la columna recién creada, haz clic en los **tres puntos `...`** (⚠️ el icono de al lado, con flechas, *contrae* la columna) $\rightarrow$ selecciona **"Establecer límite de columna"** (*Set column limit*).
* 🎬 **En pantalla:** En el modal *"Límite de columna"* deja **Mínimo** vacío y escribe en **Máximo** (**WIP - Work In Progress**) el número **`2`** $\rightarrow$ Haz clic en **Guardar**.
  * *Plan B si no ves "Establecer límite de columna":* abre **Configuración del tablero** $\rightarrow$ **Columnas** y busca **"Restricciones de columna"** (máximo de incidencias) para esa columna. Si tu versión de Jira no ofrece el límite en Scrum gestionado por el equipo, deja el nombre `Auditoría y QA (Data Steward) - WIP 2` y acláralo en la locución; verifícalo antes de grabar.
* 🎙️ **Qué decir (Locución profesional):**
  > *"Para implementar el aseguramiento de calidad (Quality Assurance) sin generar sobrecargas en las entregas del sprint, adoptamos el paradigma Scrumban: incorporamos una columna de control continuo en el tablero denominada 'Auditoría y QA (Data Steward)'.*
  > 
  > *Configuramos un límite de trabajo en curso (WIP) de dos tareas. Este principio de Lean-Kanban impide que el equipo acumule modelos o transformaciones de datos sin que el Data Steward haya auditado previamente su completitud, consistencia y ausencia de fuga de información, garantizando compuertas de calidad robustas en cada entrega."*

---

## PASO 4: Organización de los 5 Sprints en el Backlog según CRISP-DM (11:30 - 15:30)

* 🎬 **En pantalla:** En el menú lateral izquierdo, haz clic en la pestaña **"Backlog"** (arriba de Tablero).
* 🎬 **En pantalla:** Si Jira generó tareas de ejemplo (`Tarea 1`, `Tarea 2`), haz clic en los **tres puntos `...`** de cada una y selecciona **"Eliminar"**.
* ⚠️ **Límite probado:** Jira recorta el nombre del sprint a **30 caracteres**; por eso los nombres de abajo son cortos. El nombre largo del guion original va en la **meta del sprint**.
* 🎬 **En pantalla:** En la cabecera del primer sprint existente, haz clic en los **tres puntos `...`** $\rightarrow$ **"Editar sprint"** $\rightarrow$ renombra a:
  👉 **`Sprint 1: Roles y Datos (G1)`** $\rightarrow$ Actualizar.
* 🎬 **En pantalla:** Haz clic en el botón **"Crear sprint"** 4 veces para crear los sprints restantes (Jira los nombra con un número correlativo; renómbralos uno por uno con **"Editar sprint"**) según las fases de **CRISP-DM**:
  * **`Sprint 2: Comprensión y DoE`**
  * **`Sprint 3: Datos y Auditoría QA`**
  * **`Sprint 4: Modelado Algorítmico`**
  * **`Sprint 5: Evaluación, MVP y G2`**
* 🎬 **En pantalla:** En el pie de cada sprint, haz clic en **"+ Crear"** (así la historia nace ya dentro de su sprint; el tipo por defecto es *Historia*) para cargar las historias de usuario con sus etiquetas de rol. **Créalas en este orden** para que Jira les asigne `FRAUD-1` a `FRAUD-4`. La clave la pone Jira sola: **no la escribas dentro del título** (aparecería duplicada).
  * 💡 En la descripción, los criterios `- [ ]` pueden quedar como viñetas con corchetes. Si prefieres casillas reales, escribe `[] ` al inicio de cada línea y Jira las convierte en lista de tareas.

### Historia 1 (Sprint 1 - Hito G1):
* **Título:** `Formalizar necesidad de negocio y autorización de fuentes de datos reales (Hito G1)` *(clave: FRAUD-1)*
* **Etiqueta:** `PO-DataOwner`
* **Descripción a pegar:**
  ```text
  Como: Product Owner & Data Owner
  Quiero: Gestionar la autorización institucional y seleccionar la muestra real de transacciones bancarias
  Para: Validar la pertinencia empresarial y cumplir el Hito G1 sin utilizar datos sintéticos.

  Criterios de Aceptación:
  - [ ] Carta de autorización firmada o enlace a repositorio de datos abiertos reales verificado.
  - [ ] Acta de constitución del equipo con los 4 roles formalizados en Atlassian Teams.
  - [ ] Ficha técnica del proyecto con problema, justificación y objetivos aprobados.
  ```

### Historia 2 (Sprint 2 - Diseño DoE):
* **Título:** `Diseñar el protocolo experimental, variables e hipótesis estadísticas (DoE)` *(clave: FRAUD-2)*
* **Etiqueta:** `Dev-DataConsumer`
* **Descripción a pegar:**
  ```text
  Como: Equipo de Desarrollo - Analítica (Data Consumer)
  Quiero: Formular las hipótesis nula (H0) y alternativa (H1) con variables independientes y dependientes
  Para: Establecer un marco de contraste riguroso con métricas sensibles al costo financiero.

  Criterios de Aceptación:
  - [ ] Formulación matemática de H0 y H1 con nivel de significancia α = 0.05.
  - [ ] Definición de matriz de costos: $1,200 USD por falso negativo vs $15 USD por falso positivo.
  - [ ] Plan de partición temporal estratificada (80% train / 20% test).
  ```

### Historia 3 (Sprint 3 - Auditoría de Calidad):
* **Título:** `Ejecutar auditoría automatizada de calidad y dimensiones DAMA en Python` *(clave: FRAUD-3)*
* **Etiqueta:** `SM-DataSteward`
* **Descripción a pegar:**
  ```text
  Como: Scrum Master & Data Steward
  Quiero: Auditar completitud, unicidad, atípicos IQR y balance en la muestra de 4,060 transacciones
  Para: Emitir el dictamen formal de calidad y autorizar el paso a la fase de modelado.

  Criterios de Aceptación:
  - [ ] Script de auditoría en Python documentando nulos, duplicados y outliers.
  - [ ] Aprobación de la compuerta de calidad en el tablero Kanban (WIP: 2).
  ```

### Historia 4 (Sprint 5 - Hito G2):
* **Título:** `Consolidar anteproyecto de investigación y validar entregables del MVP (Hito G2)` *(clave: FRAUD-4)*
* **Etiqueta:** `PO-DataOwner`
* **Descripción a pegar:**
  ```text
  Como: Equipo de Trabajo de Grado y Product Owner
  Quiero: Integrar el anteproyecto formal bajo normas institucionales y registrar el modelo en producción
  Para: Obtener la aprobación del Hito G2 y habilitar la transición a Trabajo de Grado 2.
  ```

* 🎬 **En pantalla:** Arrastra cada historia de usuario hacia su respectivo Sprint en el Backlog (FRAUD-1 → Sprint 1, FRAUD-2 → Sprint 2, FRAUD-3 → Sprint 3, FRAUD-4 → Sprint 5). Comprueba que ninguna quede suelta en "Backlog": Jira no deja iniciar un sprint vacío.
* 🎙️ **Qué decir (Locución profesional):**
  > *"En el Backlog organizamos los cinco sprints que estructuran el cronograma del semestre. Observen la coherencia metodológica: cada sprint materializa las fases canónicas de CRISP-DM, desde la comprensión del negocio hasta el despliegue del MVP.*
  > 
  > *Cada historia cuenta con criterios de aceptación explícitos y está etiquetada con su rol dual responsable, garantizando que el Product Owner responda por la titularidad de los datos en el Hito G1 y el Data Steward lidere la auditoría de calidad."*

---

## PASO 5: Inicio del Sprint 1, Flujo en Tablero y Registro de Retrospectiva (15:30 - 18:30)

* 🎬 **En pantalla:** En la cabecera del **`Sprint 1: Roles y Datos (G1)`**, haz clic en el botón **"Iniciar sprint"**.
* 🎬 **En pantalla:** En el modal de configuración del sprint:
  * **Duración:** el valor por defecto es `2 semanas`; despliégalo y selecciona `1 semana`.
  * **Objetivo del sprint:** Escribe:
    `"Formalizar los 4 roles duales de gobernanza, validar la necesidad del negocio y cumplir el Hito G1 de acceso a datos reales."`
* 🎬 **En pantalla:** Haz clic en **"Iniciar"**. Jira te redirige automáticamente a la vista del **Tablero activo**.
* 🎬 **En pantalla:** En el tablero, toma la tarjeta `FRAUD-1` de la columna *Por hacer* y arrástrala a **"En curso"**.
* 🎬 **En pantalla:** Muévela a **"Auditoría y QA (Data Steward)"** y finalmente a **"Listo"** (*Done*).
* 🎬 **En pantalla:** En la barra superior, haz clic en el botón azul **"+ Crear"** para documentar la ceremonia obligatoria de retrospectiva:
  * **Tipo de incidencia:** Tarea (*Task*).
  * **Resumen:** `RETRO-1: Revisión y Retrospectiva de Sprint 1`.
  * **Descripción:**
    ```text
    CEREMONIA DE RETROSPECTIVA - SPRINT 1:
    - ¿Qué funcionó bien?: Rápida asignación de los 4 roles duales y consecución de la muestra real de 4,060 registros.
    - ¿Qué puede mejorar?: Estandarizar la plantilla del diccionario de datos antes de iniciar la ingesta.
    - Compromiso de mejora para Sprint 2: Configurar las pruebas automatizadas de calidad en Python.
    ```
  * **Sprint:** selecciona `Sprint 1: Roles y Datos (G1)` (aparece como *Activo*). Si no lo asignas, la tarjeta queda en el Backlog y **no aparece en el tablero**. Jira la numera `FRAUD-5` (la clave `RETRO-1` solo va en el resumen).
  * ⚠️ Al arrastrar la tarjeta a **"Listo"**, suelta el cursor dentro de la columna **Listo** (sobre las tarjetas); si queda en "Auditoría y QA", arrástrala de nuevo.
* 🎬 **En pantalla:** Mueve la tarjeta de retrospectiva a la columna **"Listo"**.
* 🎙️ **Qué decir (Locución profesional final):**
  > *"Iniciamos formalmente el Sprint 1. Durante la semana de trabajo, el equipo gestiona el flujo de actividades a través del tablero. Al cierre del ciclo semanal, registramos con rigor la ceremonia de revisión y retrospectiva con un compromiso de mejora accionable.*
  > 
  > *De esta manera dejamos nuestro entorno de Jira Software 100% operativo desde cero: registrado de forma gratuita, alineado con Scrum, con compuertas Kanban de calidad y con los cuatro roles formalizados.*
  > 
  > *En el siguiente video iniciaremos desde cero en Databricks Free Edition para implementar las Fases 1, 2 y 3 de CRISP-DM con auditoría automatizada en Python. Muchas gracias por su atención."*

---

### 📋 Checklist de Grabación en OBS:
1. Navegador web abierto en una pestaña en blanco listo para ingresar a `atlassian.com/es/software/jira`.
2. Matriz de los 4 roles copiada en el portapapeles lista para pegar, **con los nombres reales ya reemplazados**.
3. Grabación de pantalla sin audio a 1080p (la locución se graba aparte); si grabas con micrófono, pruébalo antes.
4. Sesión cerrada en Atlassian y sin sitio previo para empezar desde el registro; contraseñas y códigos fuera de cámara.

### ⚠️ Continuidad con el Video 2 (Databricks)
El Video 2 mueve la tarjeta `FRAUD-3` por el tablero hasta "Auditoría y QA (Data Steward)" y luego a "Listo". Jira solo muestra en el tablero las incidencias del **sprint activo**, y aquí `FRAUD-3` está en el Sprint 3. **Antes de grabar el Video 2**, mueve `FRAUD-3` al sprint activo (en Jira gratuito solo hay un sprint activo a la vez), o completa los sprints previos e inicia el Sprint 3. Además, ten a mano el subdominio del sitio y la columna "Auditoría y QA (Data Steward)" con su límite WIP ya creados.
