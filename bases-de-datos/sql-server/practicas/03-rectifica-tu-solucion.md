# Rectifica tu solución · 03

[Volver al capítulo](../capitulos/03-consultas-alias-orden-y-paginacion.md)

En la consulta del capítulo, cambia solo la última línea:

```sql
OFFSET 2 ROWS FETCH NEXT 2 ROWS ONLY;
```

La página 2 contiene **101 · Piñón · 24.50**. Hay tres filas tras filtrar; las dos primeras ya aparecieron en la página 1. `FETCH NEXT 2` devuelve como máximo dos filas, sin inventar otra.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** IDs 102,103,105,101.
- **Intermedia:** Página1 OFFSET0 filas 102,103; página2 OFFSET2 filas105,101.
- **Difícil:** La unión de páginas cubre exactamente 4; los empates de precio se resuelven con ID.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

OFFSET FETCH exige orden; precio e ID forman orden total. Sin ID no hay posición estable para precios iguales.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
SELECT v.id,v.pieza,v.precio FROM (VALUES (101,N'Piñón',24.50),(102,N'Tuerca',12.00),(103,N'Arandela',12.00),(104,N'Resorte',31.00),(105,N'Tapa',12.00)) v(id,pieza,precio)
WHERE v.precio<=25 ORDER BY v.precio,v.id;
SELECT v.id,v.pieza,v.precio FROM (VALUES (101,N'Piñón',24.50),(102,N'Tuerca',12.00),(103,N'Arandela',12.00),(104,N'Resorte',31.00),(105,N'Tapa',12.00)) v(id,pieza,precio)
WHERE v.precio<=25 ORDER BY v.precio,v.id OFFSET 0 ROWS FETCH NEXT 2 ROWS ONLY;
SELECT v.id,v.pieza,v.precio FROM (VALUES (101,N'Piñón',24.50),(102,N'Tuerca',12.00),(103,N'Arandela',12.00),(104,N'Resorte',31.00),(105,N'Tapa',12.00)) v(id,pieza,precio)
WHERE v.precio<=25 ORDER BY v.precio,v.id OFFSET 2 ROWS FETCH NEXT 2 ROWS ONLY;
~~~
