# 08 · Rectifica tu solución

Después de intentar la práctica, compara tu decisión y sus resultados.

~~~sql
SELECT id, titulo FROM fichas_recepcion_08 WHERE titulo = 'Teclado';
SELECT id, titulo FROM fichas_taller_08
WHERE MATCH(nota) AGAINST ('teclas' IN NATURAL LANGUAGE MODE)
ORDER BY id;
~~~

**Comprueba:** Ambas dan `2 | Teclado` con la configuración predeterminada de InnoDB, pero una coincide por título y la otra por el contenido de la nota.

[Volver al capítulo](../capitulos/08-consulta-un-catalogo-con-vistas-e-indices.md) · [Pistas](08-pistas.md)
