# 12 · Prácticas intermedias: crea un resumen a partir de una lista

[Anterior](11-practicas-faciles-predice-que-hara-cada-orden.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **lectura, validación y bucle** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

TSV separa campos con tabulación, no espacios; vacío e inválido requieren resultados diferentes.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Recibes una lista de materiales con nombres que llevan espacios y cantidades. Quieres un total, sin convertir una línea dañada en una cifra falsa.

Un archivo **TSV** separa los datos de cada fila con una tabulación. Un nombre con espacios sigue siendo un solo campo. La validación decide si una cantidad se puede usar; el cálculo se hace cuando todas las filas son válidas. Antes de escribir el guion, diseña tres resultados distintos: un resumen, un aviso por archivo vacío y un aviso por fila inválida.

## ¿Por qué?

Un informe parcial puede parecer correcto aunque una fila no se haya leído o validado.

## ¿Para qué?

Separar lectura, validación y cálculo, y comunicar con estados distintos una lista vacía y un error.

## ¿Cómo?

Lee un TSV de dos columnas: tabulación entre nombre y cantidad. Trabaja en memoria y emite el resumen solo después de validar.

![A: Lee filas; B: Valida; C: Resume](../assets/12-esquema.svg)

### 1. Procesa entradas válidas

Prepara dos filas: `Cable largo` con 03 y `Placa base` con 5. Incluye un archivo cuya última línea no termine en salto de línea.

**Cómo sabes que lo lograste:** El resultado conserva los nombres para validar y cuenta 2 filas con total 8.

### 2. Distingue dos fallos

Prueba un archivo vacío y otro con una cantidad `x`.

**Cómo sabes que lo lograste:** El vacío tiene su propio aviso/estado y el dato inválido no produce resumen parcial.

### 3. Comprueba fuente y repetición

Ejecuta dos veces la misma entrada original y compara las salidas y el archivo antes/después.

**Cómo sabes que lo lograste:** Las dos salidas son iguales, y la entrada no se modifica.

## ¿Cuándo usarlo?

Cuando tienes entradas pequeñas, controladas y con un separador acordado.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista-pistas.md) si te atoras y [Rectifica tu solución](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

Acota las cantidades y usa base 10 explícita. Un número con cero al inicio no debe convertirse en octal.

[Referencia técnica oficial](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html).

## Comprueba tu autonomía

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice cuántas filas válidas llegan con un nombre de dos palabras. | Predicción y recuento de filas/campos del dato con nombre compuesto; no lo divide por espacios. |
| Intermedia · transfiere | Prueba una fila inválida tras otra válida y un archivo vacío; registra ambos resultados. | Dos casos con datos distintos (fila inválida y vacío), resultados/códigos separados y sin informe parcial no justificado. |
| Difícil · decide | Con datos nuevos, diseña tres casos y preserva la fuente al repetir. | Tabla de tres entradas nuevas, dos ejecuciones comparables cuando válidas y evidencia de conservación de la fuente. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-12) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-12).

**Recuperación activa:** mañana, vuelve a explicar la diferencia entre lectura, validación y bucle sin mirar. En siete días, modifica la ficha intermedia con otro dato y justifica el cambio. En treinta días, plantea un caso nuevo sobre esta tarea y comprueba si puedes decidir sin consultar la solución. Ajusta los intervalos a tu disponibilidad.

**Autoevaluación:** marca «sin ayuda», «una pista», «varias pistas», «consulté solución» o «solo lectura»; repite si todavía no puedes explicar el resultado.

**Cierre del tramo:** reúne la ficha de este capítulo con las de los capítulos anteriores. Cambia los datos ficticios y explica qué conocimientos necesitas combinar. Conserva evidencia y un límite de verificación para cada comprobación; no avances por cantidad de páginas leídas.
