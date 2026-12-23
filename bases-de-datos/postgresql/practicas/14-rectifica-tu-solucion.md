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
