# 14 · Práctica intermedia: demanda por horario y mantenimiento

[Inicio](../README.md) · [← Anterior](13-practica-facil-consulta-una-estacion.md) · [Índice](README.md) · [Siguiente →](15-practica-avanzada-recupera-el-catalogo-y-verificalo.md)

Una estación de bicicletas recibe solicitudes en distintos horarios. Queremos saber cuándo concentra la demanda y si coincide con una ventana de mantenimiento. Un total diario puede ocultar una hora crítica. Hoy conectaremos fechas, agrupaciones y decisiones de mantenimiento en un informe reproducible.

## Antes de escribir

En psql, abre una sesión nueva en una base de laboratorio. `CREATE TEMP TABLE` crea una tabla que se elimina al terminar la sesión; `timestamp` guarda fecha y hora sin zona y aquí todas representan la misma hora local ficticia (no mezcles zonas). `integer` guarda enteros. `INSERT INTO … VALUES` agrega filas; las comillas simples encierran valores de texto y fecha, los paréntesis agrupan valores o argumentos, las comas los separan, el punto y coma termina una sentencia. `date_trunc('hour', momento)` redondea hacia abajo al inicio de la hora, no al valor más cercano. `AS` da un nombre a un resultado; `SUM` suma valores por grupo. `GROUP BY` agrupa filas de la misma hora, `ORDER BY` las ordena. `>=` incluye el límite inferior y `<` excluye el superior; `AND` exige ambas condiciones. Así una solicitud justo a las 10:00 no pertenece a las 09:00.

## ¿Por qué?

Una ventana de mantenimiento elegida sin conocer la demanda puede dejar usuarios sin servicio.

## ¿Para qué?

Para identificar la hora de mayor demanda y contar las solicitudes coincidentes con una ventana concreta.

## ¿Cómo?

![Hora de solicitud → Agrupa y suma → Ventana con límites](../assets/14-practica-intermedia-demanda-por-horario-y-mantenimiento.svg)

Primero identifica la hora de cada fila. Después suma cantidades por hora. Antes de ejecutar el tercer bloque, predice qué cantidad quedará dentro de la ventana 09:00–10:00.

```sql
CREATE TEMP TABLE solicitudes (momento timestamp, cantidad integer);
INSERT INTO solicitudes VALUES
 ('2026-12-23 08:40', 2), ('2026-12-23 09:05', 4),
 ('2026-12-23 09:55', 3), ('2026-12-23 10:00', 1);

SELECT date_trunc('hour', momento) AS hora, SUM(cantidad) AS demanda
FROM solicitudes GROUP BY date_trunc('hour', momento)
ORDER BY hora;

SELECT SUM(cantidad) AS afectadas FROM solicitudes
WHERE momento >= '2026-12-23 09:00'
  AND momento < '2026-12-23 10:00';
```

El informe devuelve 08:00 → 2, 09:00 → 7 y 10:00 → 1. La ventana afecta 7 solicitudes. Si devuelve 8, probablemente incluiste el límite superior. Si aparece una fila por minuto, revisa el agrupamiento. Evita trasladar este resultado a un horario real: aquí no hay zona horaria ni medidas de disponibilidad reales.

## ¿Cuándo usarlo?

Cuando necesitas decidir una ventana de mantenimiento a partir de datos comparables y comprobar los límites de un intervalo.

## Práctica

En otra sesión, prepara una tabla temporal con solicitudes de la estación Museo el 24 de diciembre: 07:50 (2), 08:00 (5), 08:30 (1), 09:00 (3), 09:45 (1). Agrupa por hora, elige la hora completa de menor demanda entre las tres observadas y cuenta cuántas solicitudes coinciden con tu ventana. Luego explica si 08:00 pertenece a una ventana que termina exactamente a esa hora, y qué dato adicional necesitarías para decidir si el mantenimiento es aceptable. Guarda las consultas, sus salidas y tu decisión razonada.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Validación:** revisión documental; ejecución en el motor y verificación del entorno pendientes. Los resultados descritos son esperados, no medidos.

[Funciones de fecha y hora de PostgreSQL 18](https://www.postgresql.org/docs/18/functions-datetime.html) · [SELECT](https://www.postgresql.org/docs/18/sql-select.html).

[← Anterior](13-practica-facil-consulta-una-estacion.md) · [Índice](README.md) · [Siguiente →](15-practica-avanzada-recupera-el-catalogo-y-verificalo.md)
