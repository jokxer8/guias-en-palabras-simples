# 14 · Rectifica tu solución

[Capítulo](../capitulos/14-practica-intermedia-demanda-por-horario-y-mantenimiento.md) · [Pistas](14-pistas.md)

En una sesión nueva:
```sql
CREATE TEMP TABLE solicitudes (momento timestamp, cantidad integer);
INSERT INTO solicitudes VALUES
 ('2026-12-24 07:50',2), ('2026-12-24 08:00',5),
 ('2026-12-24 08:30',1), ('2026-12-24 09:00',3),
 ('2026-12-24 09:45',1);
SELECT date_trunc('hour',momento) AS hora, SUM(cantidad) AS demanda
FROM solicitudes GROUP BY date_trunc('hour',momento) ORDER BY hora;
SELECT SUM(cantidad) FROM solicitudes
WHERE momento >= '2026-12-24 07:00' AND momento < '2026-12-24 08:00';
```
Totales esperados: 2, 6 y 4. Entre las horas observadas, 07:00–08:00 tiene menor demanda (2); la fila de las 08:00 queda fuera. La decisión real exigiría registros completos de esa hora y otros días, disponibilidad de estaciones alternativas, cobertura del servicio y zona horaria consistente.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** 08:00 2,09:00 7,10:00 5.
- **Intermedia:** WHERE momento>='2026-12-24 09:00' AND momento<'2026-12-24 10:00' da 7.
- **Difícil:** 10–11 da 5; ambas 12, global14; 08:59 aporta2.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

Límite inclusivo inferior y exclusivo superior evita doble cuenta de 10:00. No reemplazar con BETWEEN inclusivo ambos.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
CREATE TEMP TABLE solicitudes(momento timestamp,cantidad int);
INSERT INTO solicitudes VALUES('2026-12-24 08:59',2),('2026-12-24 09:00',3),('2026-12-24 09:59',4),('2026-12-24 10:00',5);
SELECT date_trunc('hour',momento) AS hora,SUM(cantidad) FROM solicitudes GROUP BY hora ORDER BY hora;
SELECT SUM(cantidad) FROM solicitudes WHERE momento>='2026-12-24 09:00' AND momento<'2026-12-24 10:00';
SELECT SUM(cantidad) FROM solicitudes WHERE momento>='2026-12-24 10:00' AND momento<'2026-12-24 11:00';
SELECT SUM(cantidad) FROM solicitudes;
~~~
