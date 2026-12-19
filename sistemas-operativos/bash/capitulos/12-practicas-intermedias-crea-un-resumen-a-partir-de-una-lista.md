# 12 · Prácticas intermedias: crea un resumen a partir de una lista

[Anterior](11-practicas-faciles-predice-que-hara-cada-orden.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md)

## Antes de seguir

Un archivo **TSV** separa los datos de cada fila con una tabulación. Un nombre con espacios sigue siendo un solo campo. La validación decide si una cantidad se puede usar; el cálculo se hace cuando todas las filas son válidas. Antes de escribir el guion, diseña tres resultados distintos: un resumen, un aviso por archivo vacío y un aviso por fila inválida.

Recibes una lista de materiales con nombres que llevan espacios y cantidades. Quieres un total, sin convertir una línea dañada en una cifra falsa.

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
