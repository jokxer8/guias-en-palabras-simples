# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-limpia-texto-y-convierte-una-hora.md) · [Pistas](./07-pistas.md)

El día local es 2026-12-19 (01:00 local). `COALESCE(NULLIF(TRIM(NULL),''),'sin canal')` devuelve «sin canal».


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** COALESCE(NULLIF(TRIM(valor),''),'sin canal') devuelve teléfono,sin canal,sin canal.
- **Intermedia:** DATE(CONVERT_TZ(...,'+00:00','-04:00')) devuelve 19 y 20 dic.
- **Difícil:** Cortar primero daría 20 en ambos; con +02 ambos son 20 dic.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

TRIM quita espacios, NULLIF transforma texto vacío, COALESCE etiqueta ausencia. CONVERT_TZ antes de DATE evita grupos de día incorrectos.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
SELECT COALESCE(NULLIF(TRIM('  teléfono  '),''),'sin canal') AS canal;
SELECT COALESCE(NULLIF(TRIM('   '),''),'sin canal') AS canal;
SELECT COALESCE(NULLIF(TRIM(NULL),''),'sin canal') AS canal;
SELECT DATE(CONVERT_TZ('2026-12-20 03:59:00','+00:00','-04:00')) AS dia,
       DATE(CONVERT_TZ('2026-12-20 04:00:00','+00:00','-04:00')) AS limite;
SELECT DATE('2026-12-20 03:59:00') AS dia_utc,
       DATE(CONVERT_TZ('2026-12-20 03:59:00','+00:00','+02:00')) AS dia_mas2,
       DATE(CONVERT_TZ('2026-12-20 04:00:00','+00:00','+02:00')) AS limite_mas2;
~~~
