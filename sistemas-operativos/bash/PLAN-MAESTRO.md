# Plan Maestro · Bash desde cero

[← Guía](README.md) · [Capítulos](capitulos/README.md)

| Tramo | Qué aprenderás | Cómo lo compruebas |
|---|---|---|
| 01–02 · Primeras órdenes | Terminal, Bash, comandos, argumentos y comillas. | Explicas qué leyó Bash y por qué una frase con espacios se mantiene unida. |
| 03–04 · Manejo de datos | Variables, entrada, salida y tuberías. | Pasas datos inventados entre comandos sin sobrescribir archivos. |
| 05–06 · Primer guion | Códigos de salida y condiciones. | Ejecutas dos casos y explicas por qué dan resultados distintos. |
| 07–10 · Automatiza una tarea | Bucles, funciones, validación y proyecto final. | Generas un informe repetible sin tocar datos reales. |

Cada tema responde **¿Por qué?**, **¿Para qué?**, **¿Cómo?** y **¿Cuándo usarlo?**. Trabaja en una carpeta de práctica, comprueba el resultado y marca como «solo lectura» lo que no ejecutaste.

## Recorrido capítulo a capítulo

La tabla combina capítulos disponibles y próximos capítulos en el orden de aprendizaje. **Pendiente** significa planificado, sin archivo ni fecha comprometida; **Publicado** significa que el capítulo está accesible, no que el lector ya hizo la práctica.

| Capítulo | Aprende antes | Qué puedes comprobar | Estado |
|---|---|---|---|
| [01 · Qué es Bash y tu primer comando](capitulos/01-que-es-bash.md) | Ninguno | Distingues terminal e intérprete y muestras una frase. | Publicado |
| [02 · Mantén juntas las palabras con comillas](capitulos/02-argumentos-y-comillas.md) | 01 | Compruebas cuándo una frase llega como uno o varios argumentos. | Publicado |
| [03 · Guarda un valor y úsalo con comillas](capitulos/03-guarda-un-valor-en-una-variable.md) | 02 | Reutilizas una frase y conservas sus espacios. | Publicado |
| [04 · Conecta entrada y salida con tuberías](capitulos/04-conecta-comandos-con-tuberias.md) | 03 | Seleccionas y cuentas líneas sin escribir un archivo. | Publicado |
| [05 · Lee el resultado de un comando con su código de salida](capitulos/05-lee-el-codigo-de-salida.md) | 04 | Distingues salida visible de éxito o fallo con dos casos de prueba. | Publicado |
| [06 · Escribe tu primer guion con una decisión](capitulos/06-escribe-tu-primer-guion-con-una-decision.md) | 03 y 05 | Tu script toma dos caminos con datos inventados y explica el resultado de cada uno. | Publicado |
| [07 · Recorre una lista sin romper nombres con espacios](capitulos/07-recorre-una-lista-sin-romper-nombres-con-espacios.md) | 02, 03 y 06 | Procesas cada elemento exactamente una vez, incluido el que contiene espacios. | Publicado |
| [08 · Reutiliza una comprobación con funciones](capitulos/08-reutiliza-una-comprobacion-con-funciones.md) | 06 y 07 | Llamas a una función con dos entradas distintas y compruebas que no duplica lógica. | Publicado |
| [09 · Valida argumentos y evita sobrescribir datos](capitulos/09-valida-argumentos-y-evita-sobrescribir.md) | 05 y 08 | Compruebas la entrada válida, la ausencia de argumentos y una ruta que no se debe modificar. | Publicado |
| [10 · Proyecto: genera un informe repetible de archivos de prueba](capitulos/10-genera-un-informe-repetible.md) | 07–09 | Dos ejecuciones sobre datos iguales producen un resultado coherente y no alteran los originales. | Publicado |
| [11 · Prácticas fáciles: predice qué hará cada orden](capitulos/11-practicas-faciles-predice-que-hara-cada-orden.md) | 01–10 · Ruta base | Resuelves casos breves de argumentos, comillas, variables, tuberías, salidas y lectura de condiciones, bucles y funciones. | Publicado |
| [12 · Prácticas intermedias: crea un resumen a partir de una lista](capitulos/12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md) | 11 | En datos nuevos, recorres entradas con espacios, separas validación y transformación y distingues lista vacía de dato inválido. | Publicado |
| [13 · Prácticas difíciles: ejecuta y valida un informe reproducible](capitulos/13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md) | 12 | En un directorio desechable, pruebas argumentos ausentes, rutas con espacios y resultados repetidos; verificas que el guion falla con claridad y no sobrescribe los originales. | Publicado |

**Cierre práctico · 11–13.** Estos son los últimos capítulos de la ruta. Cada nivel presenta problemas distintos y trae dos documentos separados: **Pistas** y **Rectifica tu solución**. Los enunciados incluyen el resultado que se espera, pero no los pasos de la solución. Intenta resolver primero el ejercicio, consulta las pistas solo si te hacen falta y luego compara tu evidencia con la solución explicada. [Formato de las prácticas](../../PLAN-MAESTRO.md#cierre-práctico-de-cada-guía).

**Fuentes:** [manual oficial de GNU Bash](https://www.gnu.org/software/bash/manual/bash.html) y, como apoyo complementario, [Bash Notes for Professionals](https://goalkicker.com/BashBook/) (GoalKicker y colaboradores de Stack Overflow Documentation).

## Apoyo para cada capítulo

Los ejercicios complementarios de la ruta incluyen [pistas progresivas](PISTAS-3.0.md) y [rectificación](RECTIFICA-TU-SOLUCION-3.0.md). No son nuevos capítulos. Registra la diferencia entre lectura, ejecución y autonomía; los cierres prácticos conservan sus documentos originales.

## Evaluaciones acumulativas

Al cerrar cada módulo, resuelve un caso nuevo que combina los capítulos anteriores. [Evaluaciones por módulo](EVALUACIONES-ACUMULATIVAS.md) · [Rectificación separada](RECTIFICA-EVALUACIONES-ACUMULATIVAS.md). No se agregan capítulos ni se altera el recorrido. Las evaluaciones no certifican dominio profesional ni ejecución real sin evidencia.


## Recorrido de evaluación · 3.2

Comienza por la entrada indicada en la guía. Cada cierre conduce a una evaluación acumulativa con datos concretos y una segunda oportunidad de recuperación. La práctica diaria usa autonomía 0–4, y el cierre usa la rúbrica de 100; el nivel de ayuda se registra aparte. Leer no acredita ejecución.

[Matriz de conocimientos](MATRIZ-DE-CONOCIMIENTOS.md) · [Evaluaciones por módulo](EVALUACIONES-ACUMULATIVAS.md)

- 01–02: [evaluación 01](EVALUACIONES-ACUMULATIVAS.md#módulo-01) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-01).
- 03–04: [evaluación 02](EVALUACIONES-ACUMULATIVAS.md#módulo-02) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-02).
- 05–06: [evaluación 03](EVALUACIONES-ACUMULATIVAS.md#módulo-03) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-03).
- 07–13: [evaluación 04](EVALUACIONES-ACUMULATIVAS.md#módulo-04) · [recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperación-04).

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.

**Recuperación individual y acumulativa (27/12/2026):** los capítulos previos al cierre incluyen casos concretos propios de 24 h, 7 y 30 días, con los conocimientos disponibles en esa lección; [contrasta los repasos individuales](RECTIFICA-REPASOS-INDIVIDUALES.md) después de resolver. Las actividades de módulo mantienen su calendario separado, posterior al último capítulo del tramo.
