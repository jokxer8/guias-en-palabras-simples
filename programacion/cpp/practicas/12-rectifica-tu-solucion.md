# 12 · Rectifica tu solución

[Volver al capítulo](../capitulos/12-practicas-intermedias-resuelve-busquedas-y-cambios-de-datos.md)

## P3 · Actualiza por ID

Revisa que la cantidad no sea negativa; si el iterador coincide con `end()` devuelve `false`. Si existe, asigna `it->cantidad = nueva` y devuelve `true`. Tras los rechazos queda [(30,4),(10,5),(20,1)].

## P4 · Genera un resumen reproducible

`if (a.cantidad != b.cantidad) return a.cantidad > b.cantidad; return a.id < b.id;`. La copia queda [(10,5),(20,5),(30,4)] y el orden original de IDs sigue [30,10,20]. Con vector vacío, la copia también queda vacía.
