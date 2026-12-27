# 11 · Prácticas fáciles: predice qué hará cada orden

[Anterior](10-genera-un-informe-repetible.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **argumentos, variables y estado** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Una predicción debe explicar cómo Bash lee el argumento antes de observar la salida.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Un compañero te enseña tres órdenes que parecen iguales. Antes de ejecutarlas, explica cuántos argumentos reciben y qué salida puedes esperar.

En las prácticas anteriores cambiaste datos y comprobaste salidas. Ahora haz la lectura al revés: antes de ejecutar, señala en cada caso qué texto es dato, qué símbolo cambia su interpretación y qué esperarías observar. La predicción explica el mecanismo, no solo el resultado.

## ¿Por qué?

Un espacio puede separar argumentos; un código de salida puede indicar un resultado distinto del texto impreso.

## ¿Para qué?

Predecir cómo Bash lee variables, comillas, tuberías, condiciones, bucles y funciones.

## ¿Cómo?

Usa cadenas inventadas en una carpeta temporal. Anota tu predicción, ejecuta y corrige.

![A: Predice; B: Ejecuta; C: Explica](../assets/11-esquema.svg)

### 1. Cuenta argumentos

Predice qué recibe una función llamada con `"$nombre"` y luego con `$nombre`, para `nombre='Sala Norte'`.

**Cómo sabes que lo lograste:** Distingues un argumento de dos y conservas el nombre completo.

### 2. Separa salida y estado

Predice qué muestra un filtro cuando no encuentra una línea y qué devuelve al `if`.

**Cómo sabes que lo lograste:** No confundes no imprimir una coincidencia con encontrar una fila vacía.

### 3. Sigue tres iteraciones

Ensaya un bucle con dos nombres de sala y un campo vacío, usando argumentos delimitados.

**Cómo sabes que lo lograste:** Puedes anticipar tres llamadas, incluso la del argumento vacío.

## ¿Cuándo usarlo?

Cuando una orden funciona con palabras cortas, pero cambia con nombres que llevan espacios.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](11-practicas-faciles-predice-que-hara-cada-orden-pistas.md) si te atoras y [Rectifica tu solución](11-practicas-faciles-predice-que-hara-cada-orden-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

Lee `$?` inmediatamente si lo necesitas: una orden posterior reemplaza su valor.

[Referencia técnica oficial](https://www.gnu.org/software/bash/manual/html_node/Shell-Expansions.html).

## Comprueba tu autonomía

**Datos para las actividades:** Invocaciones muestra 'Sala Norte' y muestra Sala Norte; búsquedas de Verde y Azul en «Roja Verde»; lista «Sala Norte», «Sala Sur», '' modificando Sur a «Sala  Este».

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Cuenta argumentos y justifica comillas en los casos del capítulo. | Conteo y justificación de límites por caso; incluye al menos una invocación con espacios. |
| Intermedia · transfiere | Registra código de salida distinto para dos búsquedas silenciosas. | Dos búsquedas silenciosas con estados guardados de inmediato y explicación de por qué se distinguen. |
| Difícil · decide | Sigue tres vueltas de un bucle y modifica una entrada con espacios; anota estado y salida. | Traza tres vueltas del bucle, cambia una entrada compuesta y registra el efecto sobre iteraciones, salida y estado. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-11) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-11).

**Recuperación activa:**

- **24 horas:** Compara muestra 'A B' '' con muestra A B; cuenta argumentos y explica por qué una cadena vacía puede formar parte de la lista.
- **7 días:** Define la función auxiliar `muestra() { printf 'argumentos=%s\n' "$#"; printf '<%s>\n' "$@"; }` que muestra el número de argumentos y cada uno en su línea (`$@` entre comillas conserva sus límites). Predice las llamadas con `nombre='Turno  A'`, `muestra "$nombre" ''` y `muestra $nombre`; registra cantidad, etiquetas y diferencia de espacios.
- **30 días:** Dos búsquedas silenciosas en «papel y tiza» (tiza y cable) preceden a un bucle de etiquetas. Construye una hoja de traza que guarde ambos estados antes de llamar a muestra del repaso previo y llame a la función para cada etiqueta de `nombres=('Taller Norte' '' 'Aula 3')`. Compara con una ejecución sin comillas en la expansión del arreglo y explica qué error leerías si guardaras el estado después del bucle.

[Contrasta estos dos repasos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#capítulo-11). Los plazos son orientativos y comienzan al estudiar esta lección. La recuperación del módulo tiene su propio calendario a partir del cierre de todo el tramo.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.

**Cierre del tramo:** reúne la ficha de este capítulo con las de los capítulos anteriores. Cambia los datos ficticios y explica qué conocimientos necesitas combinar. Conserva evidencia y un límite de verificación para cada comprobación; no avances por cantidad de páginas leídas.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md).
