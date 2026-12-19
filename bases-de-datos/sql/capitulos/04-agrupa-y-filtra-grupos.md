# 04 · Agrupa filas y filtra grupos

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Una fila por sala, no por revisión

En el capítulo anterior filtraste filas individuales. Aquí vas a reunir las revisiones hechas de cada sala y distinguir cuántas fichas existen de cuántas tienen minutos anotados.

## ¿Por qué?

Cada fila es una revisión, no un resumen de la sala.

## ¿Para qué?

Mostrar una fila por sala y distinguir registros de minutos medidos.

## ¿Cómo?

![Filtra revisiones → Agrupa por sala → Aplica el mínimo](../assets/04-recorrido.svg)

WHERE elige las filas que entran; GROUP BY las reúne. COUNT(*) cuenta registros y COUNT(minutos) solo valores no nulos. HAVING decide qué grupos salen.

**Entorno:** SQLite 3.55.0 (los ejemplos son de SQL general; no se afirma que otros motores tengan el mismo soporte). 

**Antes de ejecutar:** Sigue el cálculo de Norte: `WHERE` admite dos fichas hechas, `GROUP BY` las junta, `COUNT(*)` cuenta las dos y `COUNT(minutos)` solo la que tiene un número. `SUM` suma los minutos conocidos y `AVG` calcula su promedio. `HAVING` aplica el mínimo al grupo ya formado. Predice si Norte debe aparecer aunque solo tenga una medición.

```sql
CREATE TEMPORARY TABLE revisiones (sala VARCHAR(20), minutos INTEGER, estado VARCHAR(12));
INSERT INTO revisiones VALUES ('Este',12,'hecha'),('Este',18,'hecha'),
  ('Este',99,'pendiente'),('Norte',10,'hecha'),('Norte',NULL,'hecha'),('Sur',25,'hecha');

SELECT sala, COUNT(*) AS registros, COUNT(minutos) AS medidos,
       SUM(minutos) AS total, AVG(minutos) AS promedio
FROM revisiones
WHERE estado = 'hecha'
GROUP BY sala
HAVING COUNT(*) >= 2
ORDER BY sala;
```

**Resultado esperado:** Este: 2 registros, 2 mediciones, total 30, promedio 15. Norte: 2 registros, 1 medición, total 10, promedio 10. El promedio ignora el NULL y no lo convierte en cero. No selecciones columnas que no estén agrupadas ni agregadas.

## ¿Cuándo usarlo?

En informes por categoría, sede o turno. No agrupes si necesitas una fila por registro.

## Practica y comprueba

Conserva solo las salas con dos mediciones numéricas y no cambies el filtro de estado.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** SQLite: dos comprobaciones (ejemplo y práctica).

[Referencia técnica](https://www.sqlite.org/lang_select.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 7, 13, 39–43.

[← Anterior](03-ordena-y-filtra-resultados.md) · [Siguiente →](05-combina-conjuntos.md)
