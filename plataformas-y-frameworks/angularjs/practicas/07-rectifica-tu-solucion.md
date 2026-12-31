# Rectifica tu solución · capítulo 07

[← Regresa al capítulo](../capitulos/07-filtros-y-funciones-auxiliares.md)

No compares hasta entregar tu explicación.

## Práctica 1

m7 → M7 y m7; modelo m7. N8 → N8 y n8; modelo N8. Las dos vistas evalúan sus filtros por separado. El error es tomar la primera vista como dato original; el segundo caso separa la vista minúscula del original. Comprueba las tres columnas. Es válida cualquier tabla que mantenga el original y ambos resultados. Reintento: usa 'g6' y 'L3', vuelve a predecir esas tres columnas.

## Práctica 2

Original con sol: Sol, asol y sol; reparado usando `panel.zonas | filter:'sol':true`: solo sol. Lista original conserva 4 elementos. En búsqueda mar: original Marea, mar; reparado solo mar; original conserva 3. El defecto es una selección demasiado amplia, no corrupción de los originales; detecta coincidencias parciales y mayúsculas. Una alternativa válida elige explícitamente comparación estricta, preservando toda la colección. Reintento: ['Ala','ala','palanca','cielo'] con búsqueda ala; compara con y sin :true, conserva tamaño.

## Práctica 3

Original x5REF:, z2REF: y 17. Corregido REF:x5, REF:z2 y 17. En ambas versiones los originales x5, z2 y 17 permanecen. Reemplaza únicamente `return valor + marca;` por `return marca + valor;`. Detecta la inversión con dos cadenas distintas; si alteras la rama de tipos, 17 podría convertirse en texto innecesariamente. Otra solución equivalente une las dos cadenas en el orden requerido y conserva valores no textuales, sin depender del estado externo. Reintento: código 'a4', 'b8', número 25 y prefijo 'PED:'; contrasta ambas funciones antes de cerrar.
