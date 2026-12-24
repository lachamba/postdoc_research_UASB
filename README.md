# Material reproducible: Modelo de Gestión Pedagógica y Científica para la Investigación Aumentada con IA

Datos, programas, registros de comprobación y figuras del informe de investigación posdoctoral *Modelo de Gestión Pedagógica y Científica para la Investigación Aumentada con Inteligencia Artificial en la Universidad Pública Ecuatoriana*.

- **Autor:** Luis Chamba-Eras
- **Consejero:** Diego Raza Carrillo
- **Programa:** Posdoctorado en Administración, Política y Sociedad (2026-2027), Universidad Andina Simón Bolívar, Sede Ecuador

El repositorio permite recalcular los resultados del panel de expertos sintéticos (capítulo quinto y Anexo 3) y repetir la consulta de los DOI de la lista de referencias (Anexo 4).

> **Alcance del panel.** Los jueces son perfiles profesionales simulados por modelos de lenguaje. Sus juicios sirven como revisión crítica preliminar de la versión inicial del modelo. No equivalen a una validación por expertos humanos.

## Qué se puede reproducir

| Resultado | Reproducible | Cómo |
|---|---|---|
| Índices del panel, concordancia y control negativo | Sí, con valores idénticos | [Paso 1](#1-recalcular-los-resultados-del-panel) |
| Los mismos índices con un segundo programa | Sí, con valores idénticos | [Paso 2](#2-comprobar-con-un-segundo-programa) |
| Votos favorables al excluir cada modelo (Tabla 25) | Sí, con valores idénticos | [Paso 3](#3-recalcular-la-tabla-25) |
| Verificación de los DOI | Sí, pero requiere internet y la lista de referencias del informe; los registros consultados pueden cambiar | [Paso 4](#4-repetir-la-verificación-de-los-doi) |
| Los veinte juicios de los modelos de lenguaje | Se puede repetir el procedimiento, no obtener las mismas respuestas | [Repetir los juicios](#repetir-los-juicios) |
| Figuras | No: se incluyen las imágenes, no el código que las generó | [Figuras](#figuras) |

## Contenido

```text
.
├── README.md
├── LICENSE                                      Licencia MIT, aplicable solo al código
├── panel_sintetico_OE3/
│   ├── 00_protocolo_preregistrado.md            Criterios de análisis y registro de ejecución
│   ├── 01_expediente_ciego_v1.0.md              Versión inicial del modelo, evaluada por los jueces
│   ├── 02_instrumento.md                        16 ítems, escala de 1 a 5 y 7 preguntas abiertas
│   ├── 03_instruccion_jueces.md                 Instrucción común y descripción de los cinco perfiles
│   ├── juicios/                                 15 juicios del panel principal (JSON)
│   ├── control_negativo/                        Expediente con defectos sembrados y 5 juicios (JSON)
│   ├── 04_analisis_panel_sintetico.py           Programa principal: genera los archivos 05 a 07
│   ├── analisis_validez_concordancia_E3_6.py    Funciones de I-CVI, kappa, S-CVI y W de Kendall
│   ├── 05_respuestas_panel.csv                  Matriz de 15 jueces × 16 ítems
│   ├── 05b_respuestas_control.csv               Matriz del control: 5 jueces × 16 ítems
│   ├── 06_ivc_por_item.csv                      Validez de contenido por ítem
│   ├── 06_ivc_por_dimension.csv                 Validez de contenido por dimensión
│   └── 07_resumen.json                          Índices globales, por modelo, por perfil y control
├── evidencias_anexo_AI4S/
│   ├── 01_reproduccion_independiente_V5.py      Segundo cálculo, sin pandas ni numpy
│   ├── 01_resultado_V5.json                     Salida del segundo cálculo
│   ├── 02_verificacion_DOI_V1.py                Consulta de los DOI en CrossRef, DataCite y doi.org
│   └── 02_verificacion_DOI_V1*.csv              Resultados por versión del informe
└── figuras_informe_investigacion/               Figuras 1 a 12 (PNG)
```

Los códigos V-1 (localizar cada referencia) y V-5 (obtener el resultado por otra vía) son puntos de validación humana definidos en el propio modelo.

### Nombres de los juicios

Cada archivo se llama `<perfil>-<modelo>.json`; los del control llevan el sufijo `-control`. Por ejemplo, `E3-O.json` es el juicio del perfil E3 simulado con Claude Opus.

| Código | Perfil | | Código | Modelo |
|---|---|---|---|---|
| E1 | IA en educación superior | | O | `claude-opus-5-6` |
| E2 | Metodología de la investigación y formación de tesistas | | S | `claude-sonnet-5-6` |
| E3 | Normativa y calidad de la educación superior ecuatoriana | | H | `claude-haiku-5-5` |
| E4 | Publicación científica e integridad académica | | | |
| E5 | Ética de la IA y protección de datos personales | | | |

Los ítems se agrupan en cuatro dimensiones: P (pertinencia), C (coherencia interna), S (suficiencia regulatoria) e I (implementabilidad institucional). Cada JSON contiene la puntuación y la justificación de los 16 ítems (`items`) y las respuestas a las preguntas abiertas (`abiertas`).

## Requisitos

- Python 3. Los pasos se comprobaron con Python 3.9.6 en macOS.
- `numpy` y `pandas`, solo para los pasos 1 y 3. Versiones comprobadas: numpy 2.0.2 y pandas 2.3.3.
- Conexión a internet, solo para instalar los paquetes y para el paso 4.

Desde la raíz del repositorio:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy==2.0.2 pandas==2.3.3
```

## Reproducir los resultados

Todos los comandos se ejecutan desde la raíz del repositorio.

### 1. Recalcular los resultados del panel

```bash
python3 panel_sintetico_OE3/04_analisis_panel_sintetico.py
```

Tarda menos de un minuto. Lee los veinte juicios y **sobrescribe** los archivos `05`, `05b`, `06` y `07`. Para comprobar que la salida coincide con la publicada:

```bash
git diff --stat -- panel_sintetico_OE3
```

Si no muestra nada, los archivos son idénticos. Con otras versiones de los paquetes podría cambiar el formato de algún número; en ese caso, compare los valores con esta tabla:

| Indicador | Valor |
|---|---|
| Ítems con I-CVI ≥ 0,80 | 2 de 16 (P1 = 1,00; P3 = 0,93) |
| S-CVI/Ave | 0,1833 |
| S-CVI/UA | 0,0625 |
| W de Kendall | 0,8168 |
| Valor p (100 000 permutaciones, semilla 20260927) | 0,00001 |
| Media de los ítems con defecto sembrado: expediente auténtico → control | 2,64 → 2,00 |
| Media de los ítems sin manipular: expediente auténtico → control | 2,80 → 2,764 |
| Puntuaciones que bajan en ítems con defecto sembrado | 16 de 25 |
| Puntuaciones que bajan en ítems sin manipular | 7 de 55 |

### 2. Comprobar con un segundo programa

Este programa parte de los mismos JSON, pero solo usa la biblioteca estándar de Python y no importa el código del paso 1.

```bash
python3 evidencias_anexo_AI4S/01_reproduccion_independiente_V5.py panel_sintetico_OE3 | diff - evidencias_anexo_AI4S/01_resultado_V5.json && echo "Coincide"
```

El valor p es 0,00005 en lugar de 0,00001 porque se usan 20 000 permutaciones en vez de 100 000. En ambos casos es el mínimo posible: ninguna permutación igualó el W observado.

### 3. Recalcular la Tabla 25

Cuenta los votos favorables (puntuación 4 o 5) al retirar las respuestas de cada modelo:

```bash
python3 - <<'EOF'
import pandas as pd
d = pd.read_csv("panel_sintetico_OE3/05_respuestas_panel.csv", index_col=0)
for nombre, letra in [("Ninguno", None), ("Haiku", "H"), ("Opus", "O"), ("Sonnet", "S")]:
    x = d if letra is None else d[~d.index.str.endswith(letra)]
    print(nombre, len(x), (x >= 4).sum()[["P1", "P3", "C1", "S1"]].to_dict())
EOF
```

Resultado esperado:

```text
Ninguno 15 {'P1': 15, 'P3': 14, 'C1': 7, 'S1': 6}
Haiku 10 {'P1': 10, 'P3': 9, 'C1': 2, 'S1': 3}
Opus 10 {'P1': 10, 'P3': 9, 'C1': 5, 'S1': 3}
Sonnet 10 {'P1': 10, 'P3': 10, 'C1': 7, 'S1': 6}
```

### 4. Repetir la verificación de los DOI

El programa necesita un archivo de texto UTF-8 con una referencia por línea, en el formato de la lista del informe (`… doi:10.xxxx/xxxxx.`). Ese archivo no está en el repositorio: hay que copiar la lista de referencias del informe y guardarla, por ejemplo, como `referencias.txt`.

```bash
python3 evidencias_anexo_AI4S/02_verificacion_DOI_V1.py referencias.txt resultado_doi.csv
```

Resultados conservados:

| Archivo | Referencias | CrossRef | doi.org | Sin DOI |
|---|---|---|---|---|
| `02_verificacion_DOI_V1.csv` | 95 | 69 | 1 | 25 |
| `02_verificacion_DOI_V1_v6.csv` | 140 | 104 | 2 | 34 |
| `02_verificacion_DOI_V1_v7.csv` | 143 | 105 | 2 | 36 |
| `02_verificacion_DOI_V1_v8.csv` | 142 | 104 | 2 | 36 |

Los sufijos `_v6`, `_v7` y `_v8` indican la versión del informe. La versión 9 da los mismos totales que la 8.

El programa comprueba que el DOI existe y compara el título y el año. No verifica los autores ni que la fuente diga lo que se le atribuye. Una coincidencia de título inferior a 0,85 o un año distinto no implica un error (puede deberse, por ejemplo, a un título registrado en más de un idioma), pero exige revisión manual.

## Cómo se obtuvieron los juicios

- **Panel principal:** cinco perfiles × tres modelos = 15 juicios sobre el expediente `01`.
- **Control negativo:** los cinco perfiles, con Claude Sonnet, evaluaron el expediente `01b`, que contiene defectos sembrados que afectan a los ítems P4, C1, C2, S2 y S3. Estos juicios no entran en el análisis principal.
- **Ejecución:** 21 de diciembre de 2026, una sola pasada por juez y cada juicio en un contexto nuevo.
- **Criterios:** las puntuaciones 4 y 5 cuentan como «pertinente»; umbral de I-CVI, 0,80; umbral de W, 0,70; alfa, 0,05.

El [protocolo](panel_sintetico_OE3/00_protocolo_preregistrado.md) declara que los criterios se fijaron antes de obtener los juicios e incluye las incidencias de la ejecución. No se depositó en un registro público, por lo que no hay un sello de tiempo externo que lo acredite.

### Repetir los juicios

Para cada juez, prepare una carpeta vacía con estos tres archivos:

| Nombre en la carpeta del juez | Origen en el repositorio |
|---|---|
| `expediente.md` | `01_expediente_ciego_v1.0.md` o, para el control, `control_negativo/01b_expediente_control_con_defectos.md` |
| `02_instrumento.md` | `02_instrumento.md` |
| `instruccion.md` | La instrucción común de `03_instruccion_jueces.md` |

Después, abra un contexto nuevo con el modelo correspondiente y envíe el mensaje individual que figura al final de `03_instruccion_jueces.md`, con el identificador y el perfil. El juez necesita acceso de lectura y escritura a su carpeta.

Las puntuaciones pueden variar: el investigador no pudo fijar la temperatura ni la semilla, y los modelos pueden cambiar o retirarse. Por eso, los archivos de `juicios/` y `control_negativo/` son el dato de partida para reproducir los resultados. Guarde los juicios nuevos en una copia del repositorio para no sobrescribirlos.

## Figuras

Las doce figuras de `figuras_informe_investigacion/` llevan la numeración del informe. Dos representan datos incluidos en este repositorio:

| Figura | Datos |
|---|---|
| 10. Puntuaciones e I-CVI por ítem | `05_respuestas_panel.csv` y `06_ivc_por_item.csv` |
| 11. Expediente auténtico y control negativo | Filas `-S` de `05_respuestas_panel.csv` y `05b_respuestas_control.csv` |

Las figuras 2 y 6 resumen la matriz normativa y la evaluación de herramientas, cuyos datos no están en este repositorio. Las demás son esquemas conceptuales o de procedimiento.

Las figuras 1, 3 y 8 corresponden a una versión anterior a la 9 del informe. En la 3 y la 8 solo cambia la tipografía; en la figura 1, además, los números de sección remiten a la estructura anterior.

## Limitaciones

- Los quince jueces proceden de un mismo proveedor y comparten gran parte de su entrenamiento. No equivalen a quince opiniones independientes, y es probable que W esté sobrestimado.
- W mide si los jueces ordenan los ítems de forma parecida, no si aprueban el modelo.
- El control negativo mostró una discriminación parcial: C2 bajó solo 0,2 puntos y S2 no cambió.
- El cegamiento fue parcial, porque el entorno pudo mostrar el nombre de la carpeta del proyecto.
- El segundo programa (paso 2) lo generó la misma herramienta de IA que el primero. Comprueba el cálculo, pero no sustituye la revisión de otra persona.
- Las bandas de interpretación del kappa modificado («excelente», «bueno», «aceptable») están pendientes de cotejo con la fuente primaria, como advierte el código.
- Si se ejecuta directamente `analisis_validez_concordancia_E3_6.py` sobre un CSV, la salida dice «Datos reales de 15 expertos». Es un texto fijo del programa: los jueces de este panel son sintéticos.

## Uso de IA y datos personales

Se usaron modelos Claude (Anthropic) para simular a los jueces, programar los análisis y las figuras, y verificar metadatos bibliográficos. La declaración completa está en el Anexo 4 del informe. El autor asume la responsabilidad por el contenido. El estudio no recogió datos de personas.

## Cómo citar

> Chamba-Eras, Luis. 2027. *Modelo de Gestión Pedagógica y Científica para la Investigación Aumentada con Inteligencia Artificial en la Universidad Pública Ecuatoriana*. Informe de investigación posdoctoral. Quito: Universidad Andina Simón Bolívar, Sede Ecuador.

## Licencia

© 2026 Luis Chamba-Eras.

- **Datos, textos y figuras** (archivos `.md`, `.csv`, `.json` y `.png`): [Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es). Se pueden compartir y adaptar si se cita al autor, se enlaza la licencia y se indican los cambios.
- **Código** (archivos `.py` y fragmentos de código de este README): [licencia MIT](LICENSE).
