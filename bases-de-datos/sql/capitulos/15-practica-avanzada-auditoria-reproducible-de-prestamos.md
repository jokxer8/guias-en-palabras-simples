# 15 · Práctica avanzada: auditoría reproducible de préstamos

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Ahora un informe no basta: alguien debe poder comprobar qué préstamos se repiten, qué lector no existe y si una corrección propuesta deja intacto el conjunto original. Prepararemos una auditoría reproducible sobre registros ficticios e imperfectos, sin borrar datos y sin modificar un sistema real.

### Antes de escribir

`CREATE VIEW` guarda una consulta con nombre, no una copia independiente de las filas. `GROUP BY codigo` agrupa códigos que se repiten y `HAVING COUNT(*) > 1` conserva solo grupos con más de una fila. `NOT EXISTS` niega la existencia de una fila; `SELECT 1` dentro de esa condición sirve para preguntar si existe una coincidencia, no para traer sus datos. `IS NULL` reconoce ausencia si la columna admite nulos. `BEGIN` inicia una transacción, `UPDATE ... SET ... WHERE` modifica únicamente las filas que cumplen el filtro, y `ROLLBACK` revierte lo ensayado (capítulo 09). `AS` nombra, el punto indica tabla/columna, `=` compara en WHERE/ON y asigna dentro de SET; `>` compara cantidades. Comas, comillas, asterisco, paréntesis y punto y coma conservan el significado de los capítulos anteriores. `fila` identifica la fila de prueba; `codigo` identifica el préstamo según el negocio y aquí se permite repetirlo deliberadamente.

![Detecta anomalías → Ensaya sin borrar → Revierte y verifica](../assets/15-recorrido.svg)

## ¿Por qué?

Una conclusión sin datos originales ni regla de auditoría no puede repetirse. Evitar borrar candidatos permite investigar causas antes de adoptar una corrección.

## ¿Para qué?

Comprobar duplicados, relaciones incompletas y una corrección reversible. Guardar reglas, salidas y limitaciones como evidencia.

## ¿Cómo?

Abre una base SQLite desechable nueva. En el bloque de preparación hay cuatro filas; identifica cuáles tienen el mismo código y cuál apunta a un lector inexistente. Luego ejecuta cada consulta y guarda su salida antes de ensayar el cambio.

```sql
CREATE TABLE lectores(id INTEGER PRIMARY KEY, nombre TEXT);
CREATE TABLE eventos(fila INTEGER PRIMARY KEY, codigo INTEGER, lector_id INTEGER, estado TEXT);
INSERT INTO lectores VALUES (1,'Ana'),(2,'Luis');
INSERT INTO eventos VALUES (1,100,1,'abierto'),(2,100,1,'abierto'),(3,101,9,'abierto'),(4,102,2,'cerrado');
CREATE VIEW duplicados AS SELECT codigo,COUNT(*) AS cantidad
FROM eventos GROUP BY codigo HAVING COUNT(*)>1;
SELECT codigo,cantidad FROM duplicados ORDER BY codigo;
SELECT e.fila FROM eventos AS e
WHERE NOT EXISTS (SELECT 1 FROM lectores AS l WHERE l.id=e.lector_id)
ORDER BY e.fila;
SELECT COUNT(*) FROM eventos;
BEGIN;
UPDATE eventos SET lector_id=2 WHERE fila=3;
SELECT lector_id FROM eventos WHERE fila=3;
ROLLBACK;
SELECT lector_id FROM eventos WHERE fila=3;
```

Duplicados: 100/2. Relación incompleta: fila 3. Total original: 4. El ensayo muestra 2 para la fila 3; tras ROLLBACK vuelve a mostrar 9. Ese cambio solo prueba el mecanismo, no que Luis sea el lector correcto. Si no vuelve a 9, no continúes: estás en otra transacción o has confirmado el cambio.

## ¿Cuándo usarlo?

Antes de consolidar datos importados, documentar un defecto de calidad o proponer una reparación autorizada. SQLite no sustituye las comprobaciones de permisos o motores distintos.

## Practica y comprueba

En una copia desechable nueva del caso anterior añade (5,103,2,'abierto'), (6,103,2,'cerrado') y (7,104,8,'abierto'). Diseña una auditoría que enumere códigos repetidos, relaciones huérfanas y estados ordenados; compara el total de filas con los grupos de estado. Ensaya cambiar la fila 7 a lector 1 y demuestra que después de revertir conserva 8. No borres duplicados automáticamente: describe qué evidencia necesitarías para resolver cada par. Guarda datos de entrada, consultas, resultados iniciales y finales y versión del motor.

[Pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Validación:** Ejecutado en SQLite 3.55.0 en memoria: 11 resultados de ejemplo y práctica comprobados. No se probaron otros motores.

[Documentación oficial](https://www.sqlite.org/lang_select.html) · [Referencia complementaria](https://www.sqlite.org/lang_transaction.html) · [Referencia complementaria](https://www.sqlite.org/lang_createview.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/).

[← Anterior](14-practica-intermedia-informes-multi-tabla.md) · [Finaliza el recorrido y vuelve al índice →](README.md)
