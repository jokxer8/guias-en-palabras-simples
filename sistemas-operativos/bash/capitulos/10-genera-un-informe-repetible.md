# 10 · Proyecto: genera un informe repetible de archivos de prueba

[Anterior](09-valida-argumentos-y-evita-sobrescribir.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](11-practicas-faciles-predice-que-hara-cada-orden.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **bucles, función y validación** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`wc -l` cuenta saltos finales; salida normal y de errores son canales distintos; `cmp` coteja bytes; directorios y rutas con espacios se citan.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Tienes varias fichas con extensión `.txt`. Quieres saber cuántas líneas completas tiene cada una y obtener el mismo informe si nada cambió.

Lee el ejemplo como tres trabajos distintos: preparar fichas, leerlas y comparar resultados. `wc -l` cuenta saltos de línea; por eso cada ficha de prueba se prepara con líneas completas. La salida normal (informe) y la salida de errores (avisos) se guardan aparte. Anota antes qué filas esperas y qué debería mantenerse idéntico al repetir con las mismas entradas.

## ¿Por qué?
Un informe manual puede olvidar un archivo o cambiar de orden sin motivo. Si el guion mezcla avisos con resultados, además cuesta comparar dos ejecuciones.

## ¿Para qué?
Un informe **repetible** produce el mismo texto con las mismas entradas. Las filas se escriben en la salida normal; los avisos van a la salida de errores. El guion lee fichas, nunca escribe dentro de ellas.

## ¿Cómo?

![ENTRADA: Fichas de prueba; LECTURA: Cuenta líneas; SALIDA: Filas ordenadas; VERIFICACIÓN: Informes iguales](../assets/10-esquema.svg)

```text
Fichas de prueba ─┬─ ficha azul.txt   → 2 líneas
                  └─ ficha roja.txt   → 1 línea
                                ↓
                Informe ordenado por nombre → comparación
```

En una carpeta temporal nueva, ejecuta:

```bash
practica=$(mktemp -d) &&
cd "$practica" &&
mkdir fichas &&
printf '%s\n' 'azul' 'verde' > 'fichas/ficha azul.txt' &&
printf '%s\n' 'rojo' > 'fichas/ficha roja.txt'
```

Guarda como `informe.sh`:

```bash
#!/usr/bin/env bash
if (( $# != 1 )) || [[ ${1-} != fichas || ! -d fichas || -L fichas ]]; then
  printf '%s\n' 'Uso en la carpeta de práctica: bash informe.sh fichas' >&2
  exit 2
fi
export LC_ALL=C
unset GLOBSORT
shopt -s nullglob
procesadas=0

contar_lineas() {
  wc -l < "$1"
}

for archivo in fichas/*.txt; do
  [[ -f $archivo && ! -L $archivo ]] || continue
  lineas=$(contar_lineas "$archivo") || exit 1
  printf '%s\t%s\n' "${archivo##*/}" "$lineas"
  ((procesadas += 1))
done
if (( procesadas == 0 )); then
  printf '%s\n' 'No hay fichas .txt regulares que leer.' >&2
  exit 1
fi
```

Genera dos informes nuevos sin sobrescribir. El bloque se detiene si una ejecución falla.

```bash
( set -C
  bash informe.sh fichas > informe-1.tsv &&
  bash informe.sh fichas > informe-2.tsv &&
  diff -u informe-1.tsv informe-2.tsv
)
```

## ¿Cuándo usarlo?
Para comparar el resultado de tareas que se repiten con las mismas entradas. Aquí se cuenta texto simple, no se interpreta el contenido de las fichas.

## Comprueba el resultado
`diff` no muestra diferencias y devuelve 0. La ficha azul tiene 2 y la roja 1. Agrega una tercera línea a la azul y ejecuta `bash informe.sh fichas`: solo esa cifra debería cambiar. La carpeta `fichas` no recibe informes.

## Un paso más
`wc -l` cuenta caracteres de salto de línea, no renglones visibles. Un último fragmento sin salto no se cuenta. Las fichas del ejemplo se crean con `printf` para que cada línea termine correctamente. Para usar tabuladores o saltos en los nombres de archivo habría que escoger otro formato de informe o escapar esos nombres.

**Fuentes:** [Bash: expansión de nombres de archivo](https://www.gnu.org/software/bash/manual/html_node/Filename-Expansion.html) y [GNU Coreutils: wc](https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html).

## Comprueba tu autonomía

**Datos para las actividades:** Carpeta ficticia fichas: «ficha azul.txt» con azul/verde (dos líneas con salto), «ficha roja.txt» con rojo (una). Cambia roja a rojo/naranja. Añade «ficha gris.txt» vacía y considera carpeta fichas ausente en otro directorio temporal.

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice número de filas y líneas de dos fichas ficticias. | Predicción de filas y conteos según el contenido exacto de dos fichas inventadas. |
| Intermedia · transfiere | Cambia solo una ficha de práctica y compara informes anterior/posterior. | Dos informes comparados tras cambiar una sola ficha de práctica; identifica la fila modificada. |
| Difícil · decide | Diseña un informe repetible con tres fichas y una entrada que falte; registra salida, avisos, estado y conservación. | Informe con tres fichas y caso ausente; registra canal normal, aviso, código, repetición y comprobación de entradas. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-10) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-10).

**Recuperación activa:**

- **24 horas:** Fichas «a.txt» vacía y «b c.txt» con tres saltos: predice cada fila y qué estado documentar si faltara la carpeta.
- **7 días:** En una carpeta nueva con `fichas`, prepara «a b.txt» con dos saltos completos (una línea «uno», otra «dos») y «vacia.txt» vacía; añade un subdirectorio ficticio «carpeta.txt». Usa el informe.sh de la lección; genera dos salidas nuevas y compáralas. Antes de ejecutar, predice qué rutas se excluyen, el orden y los conteos.
- **30 días:** Un informe indica 1 línea para una ficha que en pantalla parece mostrar dos renglones. En una copia de laboratorio prepara «a.txt» con bytes de `printf 'uno\ndos'` (sin salto final) y «b.txt» con `printf 'uno\ndos\n'`. Usa informe.sh y contrasta conteos. Decide si un informe de renglones requeriría otra regla; no modifiques los archivos originales ni declares fallo de wc -l.

[Contrasta estos dos repasos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#capítulo-10). Los plazos son orientativos y comienzan al estudiar esta lección. La recuperación del módulo tiene su propio calendario a partir del cierre de todo el tramo.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.

**Cierre del tramo:** reúne la ficha de este capítulo con las de los capítulos anteriores. Cambia los datos ficticios y explica qué conocimientos necesitas combinar. Conserva evidencia y un límite de verificación para cada comprobación; no avances por cantidad de páginas leídas.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](11-practicas-faciles-predice-que-hara-cada-orden.md).
