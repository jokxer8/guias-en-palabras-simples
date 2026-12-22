# 11 · Consulta vistas e inspecciona planes

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Un tablero de talleres repite la misma consulta por sala. Puedes darle nombre y observar cómo el motor encuentra sus filas.

### Antes de escribir

`CREATE VIEW ... AS` guarda una consulta, no una copia de sus filas. `CREATE INDEX nombre ON tabla(columna)` crea una estructura de búsqueda. En SQLite, `EXPLAIN QUERY PLAN` muestra la estrategia, no cuánto tardó: `SCAN` recorre y `SEARCH` busca por una condición. Los paréntesis envuelven la columna del índice, y `=` compara el texto entre comillas simples.

![Lee la vista → Inspecciona el plan → Compara con índice](../assets/11-recorrido.svg)

## ¿Por qué?

Evita copiar la misma consulta y permite inspeccionar el trabajo del motor.

## ¿Para qué?

Reutilizar la selección de talleres y estudiar la búsqueda por sala.

## ¿Cómo?

1. Usa otra base SQLite de práctica. Lee el plan antes del índice y vuelve a consultarlo después, sin cambiar el filtro.
2. Antes de ejecutar las consultas, anota qué resultado esperas y por qué.
3. Ejecuta el bloque en el orden indicado; compara con el resultado esperado.

```sql
CREATE TABLE talleres(id INTEGER, sala TEXT);
INSERT INTO talleres VALUES (1,'Sur'),(2,'Norte'),(3,'Sur');
CREATE VIEW agenda AS SELECT id,sala FROM talleres;
SELECT id FROM agenda WHERE sala='Norte';
EXPLAIN QUERY PLAN SELECT id FROM agenda WHERE sala='Norte';
CREATE INDEX ix_sala ON talleres(sala);
EXPLAIN QUERY PLAN SELECT id FROM agenda WHERE sala='Norte';
```

La consulta trae 2. En SQLite de práctica, el plan normalmente cambia de `SCAN` a `SEARCH` usando `ix_sala`; el formato no es portable.

## ¿Cuándo usarlo?

Cuando una consulta se repite o debes justificar un índice; en tablas pequeñas el motor puede preferir un recorrido.

## Practica y comprueba

Consulta la sala Sur y predice sus dos IDs. Comprueba que el índice no cambia las filas.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Validación:** Ejemplo y práctica ejecutados con SQLite 3.55.0 en memoria. No se probaron otros motores.

[Documentación oficial](https://www.sqlite.org/eqp.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 16,37,47–48.

[← Anterior](10-ordena-y-detecta-duplicados.md) · [Siguiente →](12-consulta-con-parametros-y-permisos-minimos.md)
