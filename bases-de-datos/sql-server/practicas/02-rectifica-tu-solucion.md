# Rectifica tu solución · 02

[Volver al capítulo](../capitulos/02-tipos-conversiones-y-texto-unicode.md)

```sql
SELECT v.precio_texto,
       TRY_CONVERT(decimal(8,2), v.precio_texto) AS importe
FROM (VALUES (N'19.90'), (N'pendiente')) AS v(precio_texto);
```

Busca el par **19.90 → 19.90** y el par **pendiente → NULL**. No necesitas que salgan en un orden concreto: aquí no hay `ORDER BY`. El texto de la primera columna permite identificar el valor inválido.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** SELECT N'Piñón',CAST(0.00 AS decimal(8,2)).
- **Intermedia:** TRY_CONVERT(decimal(8,2),N'12.50') da12.50, '0.00' da0.00, 'por revisar' NULL.
- **Difícil:** IS NULL identifica entrada sin conversión válida; cero sigue siendo precio registrado.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

N ante literal Unicode; TRY_CONVERT devuelve NULL si conversión permitida falla. IS NULL distinto de =0.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
SELECT N'Piñón' AS pieza,CAST(0.00 AS decimal(8,2)) AS importe;
SELECT v.pieza,v.precio_texto,TRY_CONVERT(decimal(8,2),v.precio_texto) AS importe
FROM (VALUES (N'Tornillo',N'12.50'),(N'Piñón',N'0.00'),(N'Arandela',N'por revisar')) AS v(pieza,precio_texto);
SELECT v.pieza,v.precio_texto,TRY_CONVERT(decimal(8,2),v.precio_texto) AS importe
FROM (VALUES (N'Tornillo',N'12.50'),(N'Piñón',N'0.00'),(N'Arandela',N'por revisar')) AS v(pieza,precio_texto)
WHERE TRY_CONVERT(decimal(8,2),v.precio_texto) IS NULL;
~~~
