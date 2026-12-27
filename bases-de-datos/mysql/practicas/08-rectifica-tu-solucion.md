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


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** SELECT id,titulo FROM fichas_recepcion_08 ORDER BY id devuelve 1,2,3.
- **Intermedia:** MATCH(nota) AGAINST ('repuesto' IN NATURAL LANGUAGE MODE) devuelve 1 y 3 si token indexado.
- **Difícil:** Verifica texto, longitud mínima y stopwords documentadas; usa una consulta sobre datos ficticios y registra configuración, no fuerza cambios.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
