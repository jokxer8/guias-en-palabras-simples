# Rectifica tu solución · Elige columnas de una tabla

[Volver al capítulo](../capitulos/01-elige-columnas-de-una-tabla.md) · [Pistas](01-pistas.md)

Consulta solo después de intentar.

~~~sql
SELECT titulo FROM libros ORDER BY id;
SELECT disponible, titulo FROM libros ORDER BY id DESC;
SELECT id, titulo FROM libros ORDER BY id DESC;
SELECT titulo, disponible FROM libros ORDER BY id DESC;
SELECT id, titulo, disponible FROM libros ORDER BY id DESC;
~~~

Fácil: aparecen Aves del barrio, El río cercano y Mapa de lluvia. Intermedia: No/Mapa de lluvia, Sí/El río cercano y Sí/Aves del barrio. En el reto difícil la tercera y cuarta consulta son los dos informes; la quinta muestra todos los atributos y sirve de comprobación, antes y después, con filas 3, 2, 1. Las consultas son de lectura y no cambian los atributos almacenados. El orden ASC explícito en el reto fácil es una alternativa válida.

Comprueba encabezados, las tres filas y el orden. Si alguna consulta carece de ORDER BY, no asumas que siempre sale ordenada. Si redactas una consulta de control que no muestra los tres atributos, no puedes comparar los datos completos del ejemplo. Repite sin pistas y explica qué diferencia hay entre seleccionar columnas y ordenar filas.

**Comprobación 3.0 (27/12/2026):** SQLite 3.55.0 en Linux, cinco consultas de la rectificación ejecutadas sobre la preparación exacta en memoria; cinco resultados correctos y los tres registros originales intactos. Las órdenes de consola no se ejecutaron en esta comprobación. Validación pedagógica pendiente.

## Diagnóstico de la regla y repetición breve

Proyección no altera filas; SELECT id,titulo FROM libros ORDER BY id DESC mantiene todas. Si aparece un ID en el cartel, está en SELECT; si faltan filas, revisa preparación/WHERE.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.
