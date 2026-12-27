# 12 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/12-practicas-intermedias-resuelve-busquedas-y-cambios-de-datos.md) · [Pistas](12-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

ID 3 mantiene 2, ID 7 queda 6; ID 9 se rechaza, no agrega registro.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Intermedia

-1 rechazado sin cambios; 0 permitido y modifica solo 7.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Difícil

Vista 3,5,7; original 3,7,5. Si cambia ID7 a 4 vista 3,5,7 igualmente; comprueba si ID mantiene asociación.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Rectificación del ejercicio anterior (archivo conservado)

# 12 · Rectifica tu solución

[Volver al capítulo](../capitulos/12-practicas-intermedias-resuelve-busquedas-y-cambios-de-datos.md)

## P3 · Actualiza por ID

Revisa que la cantidad no sea negativa; si el iterador coincide con `end()` devuelve `false`. Si existe, asigna `it->cantidad = nueva` y devuelve `true`. Tras los rechazos queda [(30,4),(10,5),(20,1)].

## P4 · Genera un resumen reproducible

`if (a.cantidad != b.cantidad) return a.cantidad > b.cantidad; return a.id < b.id;`. La copia queda [(10,5),(20,5),(30,4)] y el orden original de IDs sigue [30,10,20]. Con vector vacío, la copia también queda vacía.
