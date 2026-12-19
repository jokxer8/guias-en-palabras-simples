# 10 · Proyecto: genera un informe repetible de archivos de prueba

[Anterior](09-valida-argumentos-y-evita-sobrescribir.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](11-practicas-faciles-predice-que-hara-cada-orden.md)

## Antes de seguir

Lee el ejemplo como tres trabajos distintos: preparar fichas, leerlas y comparar resultados. `wc -l` cuenta saltos de línea; por eso cada ficha de prueba se prepara con líneas completas. La salida normal (informe) y la salida de errores (avisos) se guardan aparte. Anota antes qué filas esperas y qué debería mantenerse idéntico al repetir con las mismas entradas.

Tienes varias fichas con extensión `.txt`. Quieres saber cuántas líneas completas tiene cada una y obtener el mismo informe si nada cambió.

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
