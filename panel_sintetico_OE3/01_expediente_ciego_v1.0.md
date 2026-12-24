# Modelo IA593-IFA — Expediente consolidado para juicio de expertos (versión ciega 1.0)

**Naturaleza:** exposición de un modelo de gestión pedagógica y científica que se somete a juicio, con sus límites declarados. La autoría y la institución se han omitido; la universidad pública ecuatoriana en la que se analizó la inserción normativa se denomina **IES-R** (institución de referencia).

## 0. Cómo leer este expediente

El modelo se somete a juicio en cuatro dimensiones: **pertinencia, coherencia interna, suficiencia regulatoria e implementabilidad institucional**. El panel no se convoca para confirmar el modelo, sino para determinar qué hay que modificar. «Verificado» significa que existe evidencia documental conservada; «propuesto», que es una decisión de diseño sin respaldo externo.

## 1. Problema, pregunta y objeto

La universidad pública ecuatoriana enfrenta simultáneamente dos exigencias: formar capacidad investigativa en el estudiantado a través de los trabajos de integración curricular, y sostener la productividad científica de su personal académico. Las herramientas de IA generativa intervienen ya en ambas actividades, sin marco institucional que determine qué usos son admisibles, qué debe verificar una persona y qué evidencia debe conservarse.

El modelo IA593-IFA es una **propuesta de gestión pedagógica y científica** para esa situación. Articula el pilar LEARN y el pilar DISCOVER del Marco IA593 en un protocolo de Investigación Formativa Aumentada (nivel formativo) y en flujos de trabajo AI4Research (nivel científico), unidos por un mismo mecanismo de trazabilidad.

**Advertencia sobre el objeto.** El Marco IA593 del que parte este modelo (cinco pilares, nueve dimensiones, tres etapas; publicado en actas de un congreso arbitrado en 2026) procede del mismo equipo que propone el modelo. Debe tratarse como hipótesis de trabajo, no como premisa.

## 2. Anclaje normativo

El modelo no se apoya en normativa específica sobre IA porque en Ecuador no existe en el ámbito académico. Se apoya en disposiciones vigentes de alcance general, verificadas en su texto:

| Norma | Disposición | Qué habilita en el modelo |
|---|---|---|
| LOES | Art. 117 | Tipología de funciones sustantivas, de la que deriva la estructura de pilares |
| Reglamento de Régimen Académico del CES | Art. 31 | **Anclaje legal de la investigación formativa**: es la disposición que hace del trabajo de integración curricular un espacio de formación investigativa |
| Reglamento de Régimen Académico del CES | Art. 38 | Ética y honestidad académica: régimen al que remite la categoría de uso inaceptable |
| Reglamento de Régimen Académico del CES | Art. 61 | Recursos de aprendizaje y plataformas tecnológicas: base de la exigencia de calificación institucional de herramientas |
| Ley Orgánica de Protección de Datos Personales | Art. 42 | Evaluación de impacto e intervención humana frente a decisiones automatizadas: **única disposición ecuatoriana que impone exigencias específicas sobre IA, y lo hace por la vía de la protección de datos** |
| Reglamento de Régimen Académico de la IES-R | Art. 250 lit. g | Consentimiento informado amplio y expreso de los sujetos de investigación |
| Reglamento de Régimen Académico de la IES-R | Art. 280 | Comité de Bioética, limitado al campo de la salud y a la manipulación de seres vivos |

El contraste de trece dimensiones reguladas contra trece instrumentos —ocho ecuatorianos y cinco referentes internacionales— arrojó **169 determinaciones**: 70 ausente, 31 cubierto en términos generales sin mención de IA, 29 no aplica, 20 exigido específicamente para IA y 19 enunciado sin exigencia. De las veinte exigencias específicas, **siete son ecuatorianas**: tres de la LOPDP (art. 42) y cuatro de la Estrategia nacional de IA (MINTEL, Registro Oficial 206, Suplemento, 19 de enero de 2026), cuya Iniciativa 21 asigna a las instituciones de educación superior la elaboración de protocolos de supervisión algorítmica verificables en transparencia, trazabilidad, explicabilidad y mitigación de sesgos. La expresión «inteligencia artificial» no aparece en el Reglamento de Régimen Académico del CES, en la LOES, en los modelos de evaluación del CACES ni en el reglamento de la IES-R.

De 13 elementos del protocolo analizados en el reglamento de la IES-R: 5 son de aplicación directa, 5 exigen desarrollo normativo interno (instructivo), 1 está pendiente de decisión, 1 exige reforma reglamentaria (tipificar el uso generativo no declarado) y 1 es vacío institucional.

## 3. Arquitectura: cinco capas

| Capa | Contenido | Pregunta que responde |
|---|---|---|
| 1 | Clasificación del uso por nivel de riesgo | ¿Qué está permitido y bajo qué régimen? |
| 2 | Modos de supervisión humana | ¿Dónde interviene una persona y en qué calidad? |
| 3 | Fases del trabajo y reparto de funciones | ¿Quién hace qué en cada momento? |
| 4 | Evidencia: la Red de Prompts y la declaración de uso | ¿Qué queda registrado? |
| 5 | Evaluación, atribución e indicadores | ¿Cómo se califica y a quién se atribuye? |

Los modos de supervisión provienen de la tríada **human-before / in / over-the-loop** (Le Dinh y otros, 2025, DOI 10.3390/info16030240, verificado). La clasificación por riesgo adopta las **cuatro** categorías de HEAT-AI (Temper, Tjoa y David, 2025, DOI 10.3389/feduc.2025.1505370, verificado).

## 4. Capa 1 — Clasificación del uso por nivel de riesgo

| Categoría de riesgo | Régimen | Usos comprendidos |
|---|---|---|
| Inaceptable | Usos prohibidos. Su detección activa el régimen de fraude académico del Art. 38 del RRA. | Delegar la formulación final de la pregunta, los objetivos o las hipótesis; generar datos y presentarlos como empíricos; encargar la elaboración del trabajo a un tercero, humano o artificial (Art. 38.d); introducir datos personales de sujetos de investigación en herramientas sin base de legitimación y sin evaluación de impacto; delegar la interpretación de resultados y las conclusiones. Además: crear o alterar imágenes de investigación primaria; emplear código generado para fabricar datos o reportar resultados de un script no ejecutado ni verificado. |
| Alto | Permitidos con verificación humana documentada por ítem y registro en la Red de Prompts. | Síntesis de literatura; extracción de datos de fuentes; análisis estadístico o cualitativo asistido; generación de hipótesis candidatas; sugerencia de diseño metodológico; visualizaciones de datos derivadas por métodos reproducibles; código que produce resultados reportados (con script conservado y reejecución). |
| Limitado | Permitidos con declaración y verificación de fuentes. | Búsqueda semántica y mapeo de literatura; traducción; reformulación; sugerencia de estructura; corrección de estilo con cambio de contenido; imágenes explicativas declaradas en el pie de figura; optimización o traducción de código. |
| Mínimo | Permitidos con declaración agregada, sin registro por ítem. | Corrección ortográfica y gramatical; formato de citas y referencias; conversión de formatos. |

**Propuesto, no verificado.** La asignación de usos concretos a cada categoría es una decisión de diseño del proponente. Los cinco usos de la categoría inaceptable son el punto donde el modelo prohíbe, y por tanto donde un error de calibración tiene el mayor coste: prohibir de más inhabilita el protocolo, prohibir de menos lo vacía.

## 5. Capas 2 y 3 — Las ocho fases

| Fase | Objeto | Qué hace la IA | Qué verifica el estudiante | Qué decide el tutor | Modo de supervisión (HCAI) | Nivel de riesgo (HEAT-AI) | Evidencia conservada |
|---|---|---|---|---|---|---|---|
| F0 | Acuerdo de uso de IA | No interviene. | Declara las herramientas que prevé usar y su propósito. | Autoriza el plan de uso, fija las categorías de riesgo aplicables al tema y descarta herramientas no admitidas. | Human-before-the-loop | — | Acuerdo de uso de IA firmado por estudiante y tutor, con lista de herramientas autorizadas. |
| F1 | Delimitación del problema y la pregunta | Sugiere encuadres, antecedentes y formulaciones alternativas. | Contrasta cada sugerencia con literatura leída; descarta las no sustentadas. | Aprueba la pregunta y los objetivos, que no pueden ser producto directo de la herramienta. | Human-in-the-loop | Inaceptable si se delega la formulación final | Red de Prompts de la fase + acta de aprobación de la pregunta. |
| F2 | Revisión de literatura | Búsqueda semántica, mapeo de literatura y síntesis. | Verifica la existencia y el contenido de cada referencia citada: que el documento exista y que diga lo que se le atribuye. | Comprueba por muestreo la verificación de referencias y su trazabilidad. | Human-in-the-loop | Limitado (búsqueda) / Alto (síntesis) | Red de Prompts + registro de verificación de referencias, con resultado por referencia. |
| F3 | Diseño metodológico | Sugiere diseños, instrumentos y procedimientos. | Justifica la elección con fuentes metodológicas; documenta lo descartado. | Aprueba el diseño y verifica que la justificación no dependa de la herramienta. | Human-in-the-loop | Alto | Red de Prompts + justificación metodológica con fuentes. |
| F4 | Recolección y tratamiento de datos | Apoya la organización y la codificación. | Comprueba que ningún dato personal o sensible se haya introducido en herramientas sin base de legitimación. | Verifica el cumplimiento de la LOPDP y, si hay perfilado, exige la evaluación de impacto del Art. 42. | Human-in-the-loop + Human-over-the-loop (CEIA) | Inaceptable si hay datos personales sin base legal | Declaración de tratamiento de datos + evaluación de impacto cuando proceda. |
| F5 | Análisis e interpretación | Ejecuta o asiste el análisis y propone lecturas. | Reproduce o comprueba el resultado por un procedimiento independiente de la herramienta. | Aprueba la interpretación, que es indelegable. | Human-in-the-loop | Alto; inaceptable si se delega la interpretación | Red de Prompts + evidencia de comprobación del resultado. |
| F6 | Redacción y edición | Corrección de estilo, reformulación y traducción. | Garantiza que el texto exprese su propio análisis; revisa que no se hayan introducido afirmaciones nuevas. | Evalúa la autenticidad de la contribución. | Human-in-the-loop | Limitado / Mínimo | Red de Prompts complementarios + control de versiones del documento. |
| F7 | Declaración, entrega y defensa | No interviene. | Consolida la declaración de uso de IA y la Red de Prompts completa. | Valida la declaración antes de autorizar la sustentación. | Human-over-the-loop | — | Declaración de uso de IA en la sección de metodología + Red de Prompts completa + registro de atribución CRediT. |

La fase F0 es un **acuerdo previo** de uso de IA entre estudiante y tutor: sin él no comienza el trabajo. La fase F7 concentra la declaración, la entrega y la defensa, y opera en modo over-the-loop.

**Nota sobre F4.** La IES-R cuenta con un comité de ética de investigación en seres humanos con reglamento propio (septiembre de 2025) y competencia sobre toda investigación con participación de personas o uso de su información, no limitada a salud; ese reglamento no menciona la inteligencia artificial en sus 132 páginas. El comité de ética en IA que el Marco prevé como auditor no está constituido. Ninguna de las dos atribuciones de competencia sobre IA es hoy vigente.

## 6. Capa 4 — Evidencia: Red de Prompts y declaración de uso

La Red de Prompts es el registro que permite reconstruir el proceso. Flujo que documenta: **problema → prompt → salida de IA → verificación humana → evidencia → interpretación → decisión → producto**. Opera sobre dos ejes: la clase del prompt determina qué se registra y el nivel de riesgo de la tarea, con qué granularidad.

### 6.1 Clases de prompt

| Clase | Función | Qué debe registrarse |
|---|---|---|
| Inicial | Abre la interacción y fija el encuadre: define la tarea, el rol, el material de entrada y el criterio de salida. | Prompt íntegro, contexto o instrucciones de sistema, entrada aportada, herramienta y versión del modelo, salida obtenida. |
| Secundario | Corrige un defecto detectado por el investigador en la salida previa. Su existencia es la prueba documental de que hubo verificación humana efectiva. | Lo anterior más: defecto detectado que motiva el prompt (vocabulario cerrado), evidencia externa consultada para detectarlo y resultado de la corrección. |
| Complementario | No altera el contenido proposicional: ajusta forma, idioma o presentación. | Registro agregado por fase o declaración global en una línea, según el nivel de riesgo de la tarea; no requiere registro por interacción. |

Para los prompts secundarios se consigna el defecto detectado con vocabulario cerrado (DF-1 referencia inexistente; DF-2 cifra incorrecta; DF-3 afirmación sin sustento en la fuente; DF-4 omisión; DF-5 sesgo o sobregeneralización; DF-6 imprecisión conceptual; DF-7 incumplimiento del encuadre) y la evidencia externa que lo acredita.

### 6.2 Régimen de registro (clase × riesgo)

| Clase | Riesgo | Régimen |
|---|---|---|
| Inicial | Mínimo | Declaración global en una línea |
| Inicial | Limitado | Registro agregado por fase |
| Inicial | Alto | Registro individual completo (plantilla A o E, todos los campos) |
| Inicial | Inaceptable | Uso prohibido. La clase del prompt no legitima la tarea: clasificar no es autorizar. |
| Secundario | Mínimo | Se absorbe en la declaración global; no procede registro diferenciado |
| Secundario | Limitado | Registro agregado por fase, indicando el tipo de defecto detectado |
| Secundario | Alto | Registro individual + defecto detectado + evidencia externa de la verificación |
| Secundario | Inaceptable | Uso prohibido. La clase del prompt no legitima la tarea: clasificar no es autorizar. |
| Complementario | Mínimo | Declaración global en una línea |
| Complementario | Limitado | Registro agregado por fase |
| Complementario | Alto | Si no toca contenido, registro agregado. Si toca citas literales, terminología de fuente o cifras, se reclasifica como secundario y pasa a registro individual |
| Complementario | Inaceptable | Uso prohibido. La clase del prompt no legitima la tarea: clasificar no es autorizar. |

Los usos inaceptables **no son declarables**: declararlos no los legitima.

### 6.3 Los trece campos de la declaración de uso

| ID | Campo | Contenido exigido |
|---|---|---|
| C1 | Herramienta y versión | Nombre comercial, versión o modelo subyacente y fecha de uso. |
| C2 | Propósito del uso | Para qué se empleó, seleccionado de una lista cerrada de 43 tareas: las 40 tareas de nivel micro de la taxonomía GAIDeT (Suchikova et al., 2026) más tres extensiones declaradas como tales —generación de imágenes explicativas, alteración de imágenes de investigación primaria y formato de citas y referencias—. Cada tarea lleva asociado su régimen en el modelo y su rol de contribución, de modo que la selección de la tarea determina el nivel de registro exigible y no queda al criterio de quien declara. Las tareas marcadas como no delegables o inaceptables no admiten declaración: su selección indica un uso que debe corregirse, no documentarse. |
| C3 | Fase del trabajo y sección afectada | Fase F1-F6 del protocolo y sección del documento donde incide. |
| C4 | Nivel de riesgo del uso | Mínimo, limitado o alto, según la capa 1 del protocolo. |
| C5 | Verificación realizada | Qué comprobó el estudiante y con qué resultado; para referencias, remite al registro de verificación. En tareas de riesgo alto se añade el número de instrucciones secundarias emitidas y los defectos que corrigieron, consignados por su código de la tipología DF-1 a DF-7. |
| C6 | Material descartado | Si se descartó salida por inexactitud o sesgo, y por qué. |
| C7 | Tratamiento de datos | Si se introdujeron datos de terceros, su naturaleza y la base que lo permite. |
| C8 | Términos de la herramienta | Constancia de que el uso no concede derechos de entrenamiento sobre el material aportado. |
| C9 | Responsabilidad | Declaración de que el estudiante asume la responsabilidad plena del contenido. |
| C10 | Financiamiento del uso de IA | Indicación de si el acceso a la herramienta empleada se financió con recursos de un tercero —proyecto de investigación, convenio, beca, licencia institucional o patrocinio— con identificación de la fuente. Tres respuestas admisibles: acceso gratuito o plan personal del proponente; financiado con recursos institucionales o de proyecto, identificando el código; financiado por un tercero externo, identificándolo. El campo se cumplimenta una sola vez por trabajo, no por interacción, y cuando la revista exige una declaración de financiamiento se remite a ella en lugar de repetirla. |
| C11 | Imágenes y figuras | Régimen graduado por tipo de imagen. Imágenes explicativas —diagramas conceptuales, diagramas de flujo, esquemas, árboles de decisión— generadas con IA: admisibles con verificación de exactitud y declaración en el pie de figura además de la declaración general. Visualizaciones de datos: admisibles solo si la salida deriva de los datos subyacentes mediante métodos reproducibles, y el uso se describe en el apartado de métodos. Imágenes de investigación primaria: no admisibles. Queda prohibido fabricar figuras que no deriven fielmente de los datos y métodos del trabajo. |
| C12 | Código generado o asistido | Qué parte del código fue generada o modificada con asistencia de inteligencia artificial, con qué herramienta y versión de modelo, y cómo se verificó el resultado. Se adjunta el script ejecutado, la versión del entorno de ejecución y la semilla aleatoria cuando el procedimiento la emplee. Si el procedimiento se ejecutó dentro de la propia herramienta y el script no puede conservarse ni reejecutarse, el uso se remite a la compuerta de análisis de datos. |
| C13 | Roles de contribución asistidos | Marca, sobre los catorce roles de la Contributor Roles Taxonomy, de aquellos en los que hubo intervención de inteligencia artificial. Los roles Supervision y Validation se marcan siempre como no asistidos: si no lo estuvieran, el trabajo no cumpliría el principio de supervisión humana. Regla de consistencia: todo rol marcado como asistido debe corresponder al menos a una entrada del registro cuyo campo C2 apunte a una tarea asociada a ese rol, y a la inversa. |


### 6.4 Lo que el tutor verifica en la declaración

| ID | Verificación del tutor |
|---|---|
| V1 | La declaración identifica herramienta, versión y fecha en cada uso registrado. |
| V2 | Cada uso de riesgo alto tiene registro por interacción, no agregado. |
| V3 | Existe registro de verificación para todas las referencias obtenidas con asistencia de IA. |
| V4 | Se declara el material descartado por inexactitud o sesgo, o se hace constar que no lo hubo. |
| V5 | No hay datos personales de terceros introducidos sin base de legitimación. |
| V6 | Consta la revisión de los términos de la herramienta respecto de derechos de entrenamiento. |
| V7 | La IA no figura como autora ni se le atribuye responsabilidad. |
| V8 | No se declara ningún uso de la categoría inaceptable; si lo hubiera, se activa el procedimiento del Art. 38 del RRA. |
| V9 | La declaración está en la sección de metodología y la Red de Prompts, en el anexo correspondiente. |

**Este es el punto más expuesto del modelo.** El proyecto no ha encontrado ninguna fuente verificada que especifique **cómo se acredita que una verificación humana ocurrió realmente**. Las nueve verificaciones anteriores comprueban que el registro existe y es coherente, no que la persona leyó lo que dice haber leído. Ninguna de las tres guías institucionales comparadas —México, Chile y España— prescribe conservar evidencia del uso de IA; el único precedente encontrado es doctrinal.

## 7. Capa 5 — Evaluación y atribución

### 7.1 Rúbrica docente, ocho criterios

| ID | Criterio | Fase | Bloques UNESCO evidenciados |
|---|---|---|---|
| R1 | Agencia en la formulación del problema | F1 | 1.1 |
| R2 | Responsabilidad declarada y atribución | F7 | 1.2 |
| R3 | Uso seguro y tratamiento de datos | F4 | 2.2 |
| R4 | Juicio ético sobre el uso | F0 y transversal | 2.1 |
| R5 | Comprensión del funcionamiento de la herramienta | F0 y F2 | 3.1 |
| R6 | Uso técnico y documentación de la interacción | F2 a F6 | 3.2 |
| R7 | Verificación de fuentes y de resultados | F2 y F5 | 1.1; 3.2 |
| R8 | Reconstruibilidad del registro | Transversal | 1.2; 3.2 |

Los bloques corresponden al *Marco de competencias para estudiantes en materia de IA* de la UNESCO (2025, DOI 10.54675/EKCU4552, verificado): cuatro ámbitos por tres niveles de dominio.

**Decisión abierta.** No está resuelto si esta rúbrica **califica** —con peso en la nota— o solo **informa** al tutor. El reglamento de la IES-R no prevé calificación separada del uso de IA, de modo que atribuirle peso exigiría desarrollo normativo.

### 7.2 Lista de cotejo previa a la sustentación

Dieciséis verificaciones, de las cuales **11 son bloqueantes**: si no se superan, no se autoriza la sustentación.

| ID | Fase | Verificación | ¿Bloqueante para autorizar la sustentación? |
|---|---|---|---|
| C1 | F0 | Existe acuerdo de uso de IA firmado por estudiante y tutor antes de iniciar el trabajo. | Sí |
| C2 | F0 | El acuerdo enumera las herramientas autorizadas y el nivel de riesgo admitido por tarea. | No |
| C3 | F1 | La pregunta y los objetivos constan aprobados por el tutor en acta. | Sí |
| C4 | F2 | Existe registro de verificación para todas las referencias obtenidas con asistencia de IA. | Sí |
| C5 | F2 | El tutor comprobó por muestreo al menos el 20 % de esas verificaciones. | No |
| C6 | F3 | La justificación metodológica remite a fuentes y no a la salida de la herramienta. | No |
| C7 | F4 | Consta declaración de tratamiento de datos. | Sí |
| C8 | F4 | Si hubo perfilado o datos personales, consta la evaluación de impacto del Art. 42 de la LOPDP. | Sí |
| C9 | F5 | Consta comprobación del resultado analítico por un procedimiento independiente de la herramienta. | Sí |
| C10 | F5 | La interpretación y las conclusiones son del estudiante, sin salida de herramienta incorporada sin transformación. | Sí |
| C11 | F6 | Existe control de versiones del documento que evidencia elaboración propia. | No |
| C12 | F6 | Los usos de riesgo mínimo están declarados de forma agregada. | No |
| C13 | F7 | La declaración de uso está en la sección de metodología y contiene los trece campos. | Sí |
| C14 | F7 | La Red de Prompts completa consta como anexo. | Sí |
| C15 | F7 | Consta el registro de atribución con CRediT y la IA no figura como autora. | Sí |
| C16 | Transversal | No se ha declarado ni detectado ningún uso de la categoría inaceptable. | Sí |

## 8. El nivel científico: flujos AI4Research

Cinco flujos elementales y uno compuesto, con 29 pasos y **once puntos de validación humana**. El flujo compuesto W3 (revisión sistemática) invoca a W1 y a W2 en etapas determinadas.

| Flujo | Nombre | Pasos |
|---|---|---|
| W1 | Búsqueda semántica y descubrimiento | 5 |
| W2 | Síntesis de literatura | 6 |
| W4 | Análisis de datos | 6 |
| W5 | Generación y evaluación de hipótesis | 6 |
| W6 | Redacción y edición | 6 |
| W3 | Revisión sistemática (compuesto, sobre PRISMA 2020) | 9 etapas |

### 8.1 Los once puntos de validación humana

| ID | Flujo | Qué se valida | Criterio de paso | Consecuencia si no se supera | Quién valida |
|---|---|---|---|---|---|
| V-1 | W1 | Existencia y correspondencia de cada referencia recuperada | Toda referencia se localiza y dice lo que se le atribuye | La referencia se descarta y se anota el motivo | Investigador |
| V-2 | W2 | Procedencia del conjunto a sintetizar | El conjunto proviene de W1.4 y esta verificado | El flujo se detiene | Investigador |
| V-3 | W2 | Correspondencia de cada afirmación sintetizada con su fuente | Cada afirmación se comprueba en el texto fuente, no en el resumen de la herramienta | La afirmación se elimina o se reformula | Investigador |
| V-4 | W4 | Existencia de herramienta admisible para el análisis de datos | Herramienta con garantia documentada de no entrenamiento y evaluación de impacto del Art. 42 de la LOPDP | EL FLUJO NO SE EJECUTA | Investigador y órgano de supervisión ética |
| V-5 | W4 | Reproducibilidad del resultado | El resultado se obtiene de nuevo sin la herramienta o por otra ruta | El resultado no se reporta | Investigador |
| V-6 | W5 | Procedencia del corpus | Corpus verificado en W1.4 o síntesis verificada en W2.3 | El flujo se detiene | Investigador |
| V-7 | W5 | Sustento de cada hipótesis propuesta | Se identifica la evidencia que la sostiene o la refuta | La hipótesis se marca como no sustentada | Investigador |
| V-8 | W6 | Integridad del sentido tras la edición | Comparación párrafo a párrafo con el original; no hay afirmaciones nuevas | Se revierte al original | Investigador |
| V-9 | W3 | Anterioridad del protocolo | Protocolo fechado antes de la primera consulta asistida | La revisión no puede presentarse como sistemática | Investigador |
| V-10 | W3 | Decisión de inclusión en el cribado | Doble revisión humana de una submuestra con registro de discrepancias | Se revisa el criterio y se repite el cribado | Investigador |
| V-11 | W3 | Exactitud de los datos extraidos | Verificación del 100 % de los campos contra el texto | El campo no se reporta | Investigador |

**V-4 es una compuerta bloqueante.** El flujo de análisis de datos se detiene ahí, porque ninguna de las herramientas evaluadas resultó admisible para esa tarea. No es un defecto de redacción del flujo: es el resultado de la evaluación, y el modelo lo hace explícito en lugar de ocultarlo. Esta compuerta coincide con lo que exige la guía de la UNAM, que obliga a validar los resultados «mediante métodos convencionales y herramientas estadísticas, así como supervisión por una persona que conozca el conjunto de datos».

### 8.2 Revisión sistemática: dónde la IA no entra

| ID | Etapa (PRISMA 2020) | Admisibilidad de la asistencia por IA | Qué es indelegable |
|---|---|---|---|
| RS1 | Protocolo y registro previo | No admisible | Indelegable |
| RS2 | Búsqueda en bases indexadas | Admisible como complemento | Ejecuta el flujo W1 por cada base |
| RS3 | Deduplicación | Admisible | Verificación por recuento |
| RS4 | Cribado por título y resumen | Admisible solo para preclasificar | Indelegable la decisión |
| RS5 | Elegibilidad a texto completo | No admisible | Indelegable |
| RS6 | Extracción de datos | Admisible con verificación total | Verificación del 100 % de los campos |
| RS7 | Evaluación de calidad y riesgo de sesgo | No admisible | Indelegable |
| RS8 | Síntesis | Admisible | Ejecuta W2 |
| RS9 | Reporte | No admisible | Indelegable |

Cuatro de las nueve etapas **no admiten asistencia de IA**: el protocolo previo, la elegibilidad a texto completo, la evaluación de calidad y riesgo de sesgo, y el reporte. La razón es la misma en los cuatro casos: son las etapas en que el juicio constituye el resultado, no un insumo del resultado.

Además, en el nivel científico la plantilla de registro exige versión del modelo, parámetros, prompt íntegro, entrada aportada y una decisión documentada de conservación (lugar, formato, plazo, responsable). Una tercera plantilla (doce campos, dos eliminatorios) cubre la conducta del personal académico cuando actúa como revisor o editor.

## 9. Las herramientas: qué se evaluó y qué salió

### 9.1 El instrumento

Rúbrica ético-funcional de 25 indicadores en seis dimensiones, con cinco reglas eliminatorias. Cada indicador se puntuó 0, 1 o 2 sobre **evidencia documental capturada y conservada**, no sobre percepción de uso.

| Dimensión | Indicadores | Eliminatorios |
|---|---|---|
| D1. Utilidad investigativa AI4R | 4 | 0 |
| D2. Privacidad y seguridad | 5 | 4 |
| D3. Transparencia algorítmica | 4 | 0 |
| D4. Conformidad FATE | 4 | 0 |
| D5. Trazabilidad metodológica | 4 | 1 |
| D6. Condiciones de acceso institucional | 4 | 0 |

### 9.2 El registro de Capa 0: herramientas autorizadas

| Herramienta | Estado | Usos autorizados | Usos no autorizados | Reglas eliminatorias activadas | Fecha de revisión prevista |
|---|---|---|---|---|---|
| Scite | Autorizada | T1 Búsqueda semántica y descubrimiento; T2 Síntesis de literatura; T4 Generación y evaluación de hipótesis | T3 (No admisible por capacidad) | Ninguna | 2027-03-25 |
| Elicit | Autorizada con restricción de insumo | T1 Búsqueda semántica y descubrimiento; T2 Síntesis de literatura; T4 Generación y evaluación de hipótesis | T3 (No admisible por privacidad) | K1 | 2027-03-25 |
| ResearchRabbit | Autorizada | T1 Búsqueda semántica y descubrimiento; T4 Generación y evaluación de hipótesis | T2 (No admisible por capacidad); T3 (No admisible por capacidad) | Ninguna | 2027-03-25 |
| Scholarcy | Autorizada con restricción de insumo | T2 Síntesis de literatura; T4 Generación y evaluación de hipótesis | T1 (No admisible por capacidad); T3 (No admisible por privacidad) | K1 | 2027-03-25 |
| Consensus | Autorizada con restricción de insumo | T1 Búsqueda semántica y descubrimiento; T2 Síntesis de literatura; T4 Generación y evaluación de hipótesis | T3 (No admisible por privacidad) | K1 | 2027-03-25 |
| Perplexity | Autorizada con restricción de insumo | T1 Búsqueda semántica y descubrimiento; T2 Síntesis de literatura; T4 Generación y evaluación de hipótesis | T3 (No admisible por privacidad) | K1 | 2027-03-25 |

### 9.3 Los tres perfiles de uso, definidos por el insumo

| ID | Perfil de uso | Insumo característico | Usos autorizados | Usos prohibidos |
|---|---|---|---|---|
| P-A | Estudiante en trabajo de integración curricular (nivel formativo, protocolo IA593-IFA) | Literatura publicada para la fase F2; su propio borrador en la fase F6 | Búsqueda y descubrimiento: Scite, Elicit, ResearchRabbit, Consensus, Perplexity. Síntesis de literatura: Scite, Elicit, Scholarcy, Consensus, Perplexity. | Introducir el propio borrador, el proyecto de titulación o datos de campo en cualquiera de las cuatro herramientas que activan K1 (Consensus, Elicit, Perplexity, Scholarcy). El borrador del estudiante es material inédito cuya originalidad se evalúa. |
| P-B | Investigador, tareas sobre material publicado (nivel científico, protocolo E2.7) | Literatura publicada y corpus bibliográfico | T1 búsqueda: Scite, Elicit, ResearchRabbit, Consensus, Perplexity. T2 síntesis: Scite, Elicit, Scholarcy, Consensus, Perplexity. T4 hipótesis: Scite, Elicit, ResearchRabbit, Scholarcy, Consensus, Perplexity, todas con reserva de capacidad. | Ninguna de las herramientas admitidas puede recibir el manuscrito inédito, ni siquiera para comprobar la síntesis (uso prohibido P3 del protocolo científico). |
| P-C | Investigador, tareas sobre material inédito o datos de sujetos | Manuscrito inédito, datos de investigación, datos personales | Ninguna herramienta del conjunto evaluado. | Las seis quedan excluidas: cuatro por K1, dos —Elicit y Perplexity— además por K2 no determinada; y las dos que superan las reglas eliminatorias, Scite y ResearchRabbit, no documentan capacidad de análisis de datos (D1.4 = 0). |

El criterio de los perfiles **no es el rol de la persona sino el material que introduce**. Un estudiante y un catedrático que introducen literatura publicada están en el mismo perfil; el mismo catedrático, al introducir un manuscrito inédito o datos de sujetos, pasa al perfil P-C. **Y el perfil P-C no tiene ninguna herramienta admisible**: el material inédito y los datos de investigación no deben introducirse en ninguna de las herramientas evaluadas.

### 9.4 Resultado por tarea

| Tarea | Admisible | Admisible con reserva | No admisible por capacidad | No admisible por privacidad | No evaluable |
|---|---|---|---|---|---|
| T1 | 4 | 1 | 1 | 0 | 0 |
| T2 | 5 | 0 | 1 | 0 | 0 |
| T3 | 0 | 0 | 2 | 4 | 0 |
| T4 | 0 | 6 | 0 | 0 | 0 |
| T5 | 0 | 0 | 0 | 0 | 6 |

Tres resultados deben leerse con atención porque limitan el modelo:

- **El análisis de datos (T3) no tiene ninguna herramienta admisible.** Cuatro de las seis quedaron excluidas por privacidad y dos por capacidad. De ahí la compuerta bloqueante V-4.
- **La redacción asistida (T5) no es evaluable** con esta rúbrica: no tiene indicador que la mida. Es una insuficiencia del instrumento, no una prohibición del uso.
- **La generación de hipótesis (T4) es admisible con reserva en las seis herramientas**, porque ninguna documenta cómo genera las sugerencias que ofrece.

## 10. Conformidad regulatoria y brechas

De las trece dimensiones reguladas: 3 sin brecha; 5 con brecha del corpus ecuatoriano frente a estándares internacionales; 2 con brecha cubierta por la práctica universitaria comparada; 1 con exigencia adyacente en la Estrategia nacional de IA (conservación y trazabilidad); y **2 que nadie exige** (clasificación de usos por riesgo y contratación institucional de herramientas).

Lista de cotejo de 21 ítems, autoaplicada: **7 conformes, 11 parcialmente conformes y 3 no conformes**.

| Ítem | Norma | Verificación | Justificación del estado |
|---|---|---|---|
| C07 | LOPDP Art. 42 | ¿Se realiza evaluación de impacto antes de emplear herramientas que elaboren perfiles de estudiantes con efectos sobre su situación académica? | El requisito RD11 lo incorpora al protocolo y el indicador D2.5 lo evalúa en las herramientas, pero **no existe ninguna evaluación de impacto realizada**, y cuatro de las seis herramientas evaluadas no documentan su tratamiento de decisiones automatizadas |
| C12 | RRA IES-R Art. 14 | ¿El uso generativo no declarado está tipificado en el régimen disciplinario institucional? | Es la única reforma reglamentaria que el protocolo requiere y no se ha realizado |
| C18 | RRA IES-R Arts. 231, 232 y 237 | ¿La rúbrica docente sobre el uso de IA califica o solo informa? | El reglamento no prevé una calificación separada del uso de IA: cuestión abierta en la decisión D34 |

### 10.1 Ajustes operativos propuestos al Marco IA593

| ID | Ámbito | Ajuste | Prioridad |
|---|---|---|---|
| AO-01 | Gobernanza | Condicionar la exigencia de reporte técnico a un acto normativo previo que atribuya la competencia, y enunciar la atribución como propuesta de diseño institucional y no como competencia vigente. | Alta |
| AO-02 | Trazabilidad | Vocabulario cerrado con definiciones funcionales, seis reglas de clasificación, campo obligatorio de defecto detectado para las instrucciones secundarias con tipología de siete categorías, y matriz de régimen de registro que cruza clase con nivel de riesgo. | Alta |
| AO-03 | Trazabilidad | Incorporar plazos diferenciados de conservación y supresión conforme al principio de conservación de la LOPDP, con responsable identificado y soporte definido. | Alta |
| AO-04 | Protección de datos | Realizar la evaluación de impacto como condición previa a la adopción institucional | Crítica |
| AO-05 | Gestión del riesgo | Incorporar como capa explícita del marco las cuatro categorías de riesgo —inaceptable, alto, limitado y mínimo— con la lista de usos inaceptables que no se legitiman por declaración. | Alta |
| AO-06 | Infraestructura | Incorporar la contratación institucional como condición de admisibilidad y no como recomendación: ninguna herramienta cuyo tratamiento de datos dependa de un plan de pago puede declararse admisible para trabajo estudiantil. | Alta |
| AO-07 | Flujos de trabajo | Sustituir la recomendación genérica por una compuerta bloqueante: la tarea no se delega mientras no exista herramienta admisible, y la verificación por método independiente es obligatoria cuando se delegue. | Alta |
| AO-08 | Instrumentos | Declararla expresamente fuera del alcance del instrumento de evaluación o construir un indicador específico | Media |
| AO-09 | Demarcación | Diferenciar las dos plantillas y hacer explícita la demarcación: el nivel formativo acredita aprendizaje supervisado; el científico, reproducibilidad. | Media |
| AO-10 | Supervisión humana | Adoptar la tríada supervisión previa, en curso y posterior, asignando a cada paso del flujo un modo determinado en lugar de declarar genéricamente que existe intervención humana. | Media |
| AO-11 | Verificación | Declararlo como límite estructural del modelo y no intentar resolverlo mediante una plantilla adicional | Media |
| AO-12 | Estrategia normativa | Concentrar el desarrollo normativo en las tres dimensiones de vacío y adoptar por transferencia el precedente comparado en las cuatro consolidadas, en lugar de legislar de nuevo lo ya resuelto. | Media |
| AO-13 | Trazabilidad | Declarar explícitamente que el protocolo de trazabilidad del modelo cubre un objeto distinto y contiguo al de la Iniciativa 21, y proponerlo como componente de la respuesta institucional a esa iniciativa en lugar de como exigencia autónoma | Alta |
| AO-14 | Instrumentos | Incorporar el test de sustancialidad como herramienta de decisión para los casos que la tabla de granularidad no resuelve, y añadir a la fundamentación de la regla de granularidad la prevención de la fatiga y del estigma de declaración. | Media |
| AO-15 | Instrumentos | Añadir a la guía de declaración un décimo campo (C10) de financiamiento del uso de IA, con tres respuestas cerradas —acceso gratuito o plan personal; recursos institucionales o de proyecto, identificando el código; tercero externo, identificándolo—, cumplimentado una sola vez por trabajo y no por interacción, y con remisión a la | Media |
| AO-16 | Alcance | Extender el modelo a los roles de revisión por pares y edición mediante una tercera plantilla de registro (doce campos, dos eliminatorios: no introducción de manuscrito inédito en sistemas abiertos, y no delegación del juicio de mérito), limitada a la conducta del personal académico de la institución cuando actúa en esos roles | Alta |
| AO-17 | Instrumentos | Incorporar el campo C11 a la guía de declaración y tres filas al cuadro de clasificación por riesgo: fabricación o alteración de imágenes de investigación primaria como uso inaceptable, visualizaciones de datos derivadas de los datos como uso de riesgo alto con descripción en métodos, e imágenes explicativas como uso de riesgo l | Alta |
| AO-18 | Instrumentos | Adoptar el vocabulario de GAIDeT como lista cerrada del campo C2, íntegro y sin supresiones, para preservar la interoperabilidad con las declaraciones generadas bajo esa taxonomía | Media |
| AO-19 | Instrumentos | Incorporar el código a la clasificación por riesgo mediante un régimen de diez reglas (CD-1 a CD-10) construido sobre una separación que el modelo no había explicitado: obtener código no implica transferir datos, de modo que el régimen del código no coincide con la compuerta de análisis de datos | Alta |
| AO-20 | Declaración y trazabilidad | Añadir el campo C13 con la marca de intervención de inteligencia artificial por rol CRediT, como complemento y no sustituto de la organización por tarea y fase: la primera sirve a la atribución editorial, la segunda a la trazabilidad interna | Media |


## 11. Límites declarados del modelo

1. **Circularidad de origen.** El marco de partida procede del mismo equipo que propone el modelo.
2. **Ninguna aplicación empírica.** El protocolo no se ha pilotado con estudiantes ni los flujos con investigadores.
3. **La evidencia sobre herramientas mide lo que los proveedores publican**, capturada en un solo día y con revisión prevista a seis meses.
4. **No hubo segundo evaluador humano independiente** de la captura documental.
5. **«Investigación aumentada» tiene base bibliográfica frágil** (informes sin arbitraje y un artículo arbitrado reciente).
6. **Cómo se acredita que una verificación humana ocurrió no está resuelto**: el registro acredita que existe y es coherente, no que la persona leyó.
7. **El análisis de datos queda sin herramienta admisible** (compuerta V-4).
8. **La comparación de políticas universitarias no incluye ninguna universidad ecuatoriana.**
9. **La inserción normativa se determinó sobre el reglamento de una sola universidad.**
10. **La carga de trabajo del tutor no se ha medido** y la contratabilidad desde Ecuador se verificó en una sola de las nueve herramientas cribadas.
11. **Tres incumplimientos de conformidad siguen abiertos**; ninguno se resuelve con un documento.
