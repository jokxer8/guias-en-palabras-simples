# 08 · Rectifica tu solución

Después de intentar la práctica, compara tu decisión y sus resultados.

~~~sql
INSERT INTO materiales (id, nombre, ubicacion)
VALUES (3, 'Linterna', 'Estante B');
SELECT nombre, ubicacion FROM materiales WHERE ubicacion IS NOT NULL;
~~~

**Comprueba:** Solo `Linterna | Estante B`.

[Volver al capítulo](../capitulos/08-crea-y-puebla-tablas-de-practica.md) · [Pistas](08-pistas.md)
