# Protocolo del panel de expertos sintéticos (OE3)

**Fijado el 21 de diciembre de 2026, antes de obtener ningún juicio.** Ningún criterio se modifica después de ver los datos.

1. **Qué mide.** Validez de contenido y coherencia del modelo según jueces simulados por modelos de lenguaje. No equivale al juicio de expertos humanos ni lo sustituye como evidencia de aceptación, utilidad o viabilidad real.
2. **Panel principal (n = 15).** Cinco perfiles expertos × tres modelos de lenguaje (Claude Opus, Claude Sonnet, Claude Haiku). El número es múltiplo de cinco para que el umbral 0,80 sea alcanzable de forma exacta (12 de 15).
   - E1 Inteligencia artificial en educación superior
   - E2 Metodología de la investigación y formación de tesistas
   - E3 Normativa y aseguramiento de la calidad de la educación superior ecuatoriana (CES, CACES)
   - E4 Publicación científica e integridad académica
   - E5 Ética de la IA y protección de datos personales
3. **Independencia.** Cada juicio se produce en un contexto nuevo, sin acceso a los demás, con el mismo expediente (01) e instrumento (02). Una sola pasada; no se repite ni se descarta ningún juicio completo. Solo se repite una ejecución si falla técnicamente o devuelve datos incompletos, y se deja constancia.
4. **Cegamiento.** El expediente omite autoría e institución. El entorno de ejecución puede exponer el nombre de la carpeta de trabajo: el cegamiento es parcial.
5. **Instrumento.** 16 ítems, escala 1-5; 4 y 5 = pertinente. Justificación obligatoria si la puntuación es ≤ 3. Preguntas A5 y A6 obligatorias.
6. **Análisis principal.** I-CVI por ítem (umbral 0,80), kappa modificado, S-CVI/Ave y S-CVI/UA, W de Kendall con corrección por empates (umbral 0,70) y prueba de permutación (100 000; semilla 20260927; alfa 0,05).
7. **Análisis secundario.** Resultados por perfil y por modelo; W dentro de cada modelo y dentro de cada perfil.
8. **Control negativo (n = 5).** Los cinco perfiles, con Claude Sonnet, juzgan un expediente con cinco defectos sembrados que afectan a los ítems P4, C1, C2, S2 y S3. Si el panel discrimina, esos ítems deben puntuar por debajo de sus pares del expediente auténtico (mismo perfil, mismo modelo) y los ítems no manipulados no deben caer en la misma medida. Los juicios de control no entran en el análisis principal.
9. **Uso de los resultados.** Todo ítem con I-CVI < 0,80 obliga a una modificación o a declarar la limitación. No se realiza segunda ronda sobre el modelo modificado.

10. **Ajuste de redacción previo.** El ítem P4 decía «los cinco usos»; se retiró el numeral porque la versión 1.0 del modelo añade a la lista los usos de imagen y de código.

## Registro de ejecución (posterior al protocolo)

- Modelos efectivamente usados: `claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`. 20 ejecuciones, 21 de diciembre de 2026, una pasada por juez, temperatura y semilla no controlables por el investigador.
- Incidencia técnica: el juicio de control E4 no se guardó porque dos jueces de control usaron a la vez el mismo nombre de archivo auxiliar. Se recuperó íntegro de la transcripción de ese mismo juez, sin repetirlo. Se comprobó que las justificaciones de los otros 19 archivos proceden de la transcripción de su propio juez.
- Cegamiento: los jueces no abrieron archivos fuera de su carpeta, pero al listar directorios varios vieron que existía la carpeta contigua; el entorno pudo mostrar el nombre de la carpeta del proyecto.
