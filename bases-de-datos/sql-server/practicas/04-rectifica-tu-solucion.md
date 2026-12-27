# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-variables-fechas-y-decisiones.md) · [Volver a las pistas](./04-pistas.md)

El 13 da «Vence hoy» y el 12 «En plazo». El vencimiento sigue siendo 2026-12-13.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** DATEADD(day,2,recepcion) da 22 dic.
- **Intermedia:** 21 En plazo,22 Vence hoy,23 Vencido.
- **Difícil:** Condiciones >,=,ELSE se excluyen y cubren casos de fecha válida; prueba las tres por separado.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

DATEADD(day,2,fecha) cruza mes; CASE debe separar igualdad y mayor. Orden de condiciones evita capturar hoy como vencido.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
DECLARE @recepcion date=DATEFROMPARTS(2026,12,20),@plazo int=2;
DECLARE @vence date=DATEADD(day,@plazo,@recepcion);
SELECT @vence AS vencimiento;
SELECT v.control,@vence AS vencimiento,
CASE WHEN v.control>@vence THEN N'Vencido' WHEN v.control=@vence THEN N'Vence hoy' ELSE N'En plazo' END AS estado
FROM (VALUES (DATEFROMPARTS(2026,12,21)),(DATEFROMPARTS(2026,12,22)),(DATEFROMPARTS(2026,12,23))) v(control);
~~~
