# 11 · Prácticas fáciles: predice qué hará cada orden

[Anterior](10-genera-un-informe-repetible.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md)

## Antes de seguir

En las prácticas anteriores cambiaste datos y comprobaste salidas. Ahora haz la lectura al revés: antes de ejecutar, señala en cada caso qué texto es dato, qué símbolo cambia su interpretación y qué esperarías observar. La predicción explica el mecanismo, no solo el resultado.

Un compañero te enseña tres órdenes que parecen iguales. Antes de ejecutarlas, explica cuántos argumentos reciben y qué salida puedes esperar.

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
