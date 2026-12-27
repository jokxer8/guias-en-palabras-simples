# 03 · Rectifica tu solución

[Volver al capítulo](../capitulos/03-tiempo-zonas-e-intervalos.md)

```sql
SELECT (TIMESTAMPTZ '2026-12-17 09:00:00-04:00'
        + INTERVAL '45 minutes') AT TIME ZONE 'UTC' AS devolver_utc;
```

**Comprobación esperada:** Resultado: 2026-12-17 13:45:00. La salida representa el reloj de UTC; no contiene un sufijo de zona porque AT TIME ZONE aquí devuelve un timestamp sin zona.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Retirada UTC 19 dic 03:30 y local 18 dic 23:30.
- **Intermedia:** + INTERVAL '90 minutes' da 19 dic 01:00 local.
- **Difícil:** En UTC devolución 05:00, mismo instante, diferencia local de fecha no significa distinto préstamo.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

timestamptz identifica instante; AT TIME ZONE presenta otra zona. INTERVAL se suma antes de presentar fecha local.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
WITH reserva AS (SELECT TIMESTAMPTZ '2026-12-18 23:30:00-04:00' AS retirada)
SELECT retirada AT TIME ZONE 'UTC' AS hora_utc,retirada AT TIME ZONE 'America/Santo_Domingo' AS hora_local,
(retirada+INTERVAL '90 minutes') AT TIME ZONE 'America/Santo_Domingo' AS retorno_local,
(retirada+INTERVAL '90 minutes') AT TIME ZONE 'UTC' AS retorno_utc FROM reserva;
~~~
