# 10 · Agrupa cambios con una transacción

[Inicio](../README.md) · [← Anterior](09-compara-lecturas-y-planes-con-un-indice.md) · [Índice](README.md) · [Siguiente →](11-comprueba-una-copia-antes-de-restaurar.md)

Un taller registra el traslado de una caja entre dos estantes. Si falta registrar el destino, no debe quedar descontada del origen. Una transacción permite decidir si se conservan todos los cambios o ninguno.

## Antes de escribir

En una ventana de consulta de SSMS conectada solo al laboratorio, crea una tabla temporal: `#` identifica una tabla temporal local a la conexión. `int` indica números enteros. `INSERT … VALUES` agrega las dos filas; la coma separa columnas o filas. `BEGIN TRANSACTION` abre una unidad de trabajo y `ROLLBACK TRANSACTION` la deshace; `COMMIT TRANSACTION` la confirmaría. `UPDATE … SET` modifica una columna, `WHERE` selecciona la fila, `=` asigna dentro de SET y compara dentro de WHERE. `-` resta y `+` suma. `ORDER BY` ordena; `DROP TABLE` retira solo la tabla temporal de este ejercicio. Cada instrucción termina en punto y coma, y los paréntesis encierran la definición o los datos de una fila.

## ¿Por qué?

Un cambio sin su pareja dejaría el inventario en un estado incorrecto.

## ¿Para qué?

Para mantener coherentes los dos lados de un movimiento.

## ¿Cómo?

![Inicia → Agrupa dos cambios → Confirma o deshace](../assets/10-agrupa-cambios-con-una-transaccion.svg)

Antes de ejecutar, anota qué resultado esperas en el último paso. Lee los bloques en orden, de preparación a comprobación.

```sql
CREATE TABLE #EstantesGuias10 (id int, cajas int);
INSERT INTO #EstantesGuias10 VALUES (1, 8), (2, 2);
BEGIN TRANSACTION;
UPDATE #EstantesGuias10 SET cajas = cajas - 1 WHERE id = 1;
UPDATE #EstantesGuias10 SET cajas = cajas + 1 WHERE id = 2;
SELECT id, cajas FROM #EstantesGuias10 ORDER BY id;
ROLLBACK TRANSACTION;
SELECT id, cajas FROM #EstantesGuias10 ORDER BY id;
DROP TABLE #EstantesGuias10;
```

La primera consulta muestra 7 y 3; la segunda vuelve a 8 y 2. En tablas compartidas el motor puede mantener bloqueos hasta el cierre; no dejes una transacción abierta mientras te vas. Si el bloque quedó interrumpido tras BEGIN, ejecuta ROLLBACK en esa misma conexión antes de repetir. Este ejemplo comprueba reversión, no reproduce concurrencia.

## ¿Cuándo usarlo?

Cuando dos operaciones de negocio deben conservarse juntas o deshacerse juntas.

## Práctica

Simula un traslado de dos cajas, primero deshecho y luego confirmado en otra ejecución. Predice ambas salidas finales.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Validación:** revisión documental. No se ejecutó en SQL Server; los resultados indicados son los esperados.

[Referencia oficial](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/begin-transaction-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/): 63,72,90,105.

[← Anterior](09-compara-lecturas-y-planes-con-un-indice.md) · [Índice](README.md) · [Siguiente →](11-comprueba-una-copia-antes-de-restaurar.md)
