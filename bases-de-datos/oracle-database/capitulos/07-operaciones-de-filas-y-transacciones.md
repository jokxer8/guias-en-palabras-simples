# 07 · Operaciones de filas y transacciones

[← Capítulo 06](06-funciones-estadisticas-y-ventanas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-bloques-plsql-y-variables.md)

## Empieza por la idea

Una tienda ficticia recibe mercancía. Quiere registrar cinco unidades nuevas, pero alguien anota por error un retiro que no ocurrió. Necesitamos distinguir un cambio pendiente de uno confirmado.

## ¿Por qué?

Una operación puede modificar datos correctamente y aun así ser equivocada para el negocio. La transacción permite decidir si conservamos o deshacemos cambios relacionados antes de confirmarlos.

## ¿Para qué?

Insertar, consultar, actualizar y eliminar filas ficticias de modo controlado, usar un punto de retorno y distinguir qué garantiza COMMIT de lo que hace ROLLBACK.

## ¿Cómo?

![Cambia datos, verifica las filas y confirma o deshace.](../assets/07-recorrido.svg)

### Las piezas antes de tocar filas

- DML son instrucciones que manipulan filas. `INSERT INTO tabla (id, cantidad) VALUES (1, 10)` indica columnas y sus correspondientes valores en el mismo orden; la coma separa elementos.
- `UPDATE tabla SET cantidad = cantidad + 5 WHERE id = 1` calcula el valor nuevo con el anterior más cinco. El signo igual en SET asigna a una columna, y en WHERE compara. `DELETE FROM tabla WHERE id = 1` retira la fila que cumple el filtro. Nunca omitas WHERE en estos ejercicios.
- Una transacción agrupa cambios pendientes. `COMMIT;` confirma cambios y termina la transacción. `ROLLBACK;` deshace los cambios pendientes de toda la transacción; no vuelve atrás un COMMIT.
- `SAVEPOINT recepcion;` coloca una marca con nombre dentro de la transacción. `ROLLBACK TO SAVEPOINT recepcion;` deshace solo lo posterior a la marca y deja la transacción abierta.
- DDL, como CREATE TABLE, define objetos. Oracle realiza confirmaciones implícitas con DDL; por eso no debes ejecutar DDL en medio de la prueba de deshacer.
- El punto y coma final delimita la sentencia en el cliente. En SQL*Plus, `SET AUTOCOMMIT OFF` es una orden del cliente (no SQL), sin punto y coma. En una interfaz distinta comprueba la opción equivalente; si no mantiene la misma sesión o confirma automáticamente, no ejecutes esta prueba allí.

### Paso 1: identifica una sesión nueva y aislada

Usa Oracle Database Free local de laboratorio, una sesión nueva sin cambios ajenos pendientes y una cuenta autorizada del esquema desechable. No uses producción, SYS ni datos reales. En SQL*Plus:

```sql
SET AUTOCOMMIT OFF
SELECT USER FROM dual;
SELECT table_name FROM user_tables WHERE table_name = 'INVENTARIO_07_LAB';
```

USER identifica la cuenta; USER_TABLES describe tablas propias y TABLE_NAME contiene el nombre. Oracle guarda normalmente los nombres sin comillas en mayúsculas. Si el esquema no es el de práctica, hay una tabla con ese nombre, o no puedes verificar autocommit apagado, detente; si solo existe el nombre, utiliza otro en todas las sentencias.

### Paso 2: establece el estado base

Recuerda del capítulo 04 que NUMBER permite números, PRIMARY KEY impide identificadores duplicados y CHECK exige una condición.

```sql
CREATE TABLE inventario_07_lab (
    id NUMBER PRIMARY KEY,
    cantidad NUMBER NOT NULL CHECK (cantidad >= 0)
);
INSERT INTO inventario_07_lab (id, cantidad) VALUES (1, 10);
INSERT INTO inventario_07_lab (id, cantidad) VALUES (2, 4);
COMMIT;
SELECT id, cantidad FROM inventario_07_lab ORDER BY id;
```

Ahora el estado confirmado es (1, 10), (2, 4). No crees otra tabla hasta que finalices la transacción siguiente.

### Paso 3: revisa y vuelve al punto de retorno

Antes del UPDATE, verifica la fila de ID 1. El operador mayor o igual, `>=`, del CHECK exige que el valor nunca sea negativo.

```sql
SELECT id, cantidad FROM inventario_07_lab WHERE id = 1;
UPDATE inventario_07_lab SET cantidad = cantidad + 5 WHERE id = 1;
SAVEPOINT recepcion;
SELECT id, cantidad FROM inventario_07_lab WHERE id = 2;
DELETE FROM inventario_07_lab WHERE id = 2;
SELECT id, cantidad FROM inventario_07_lab ORDER BY id;
```

Espera una fila, (1, 15). Predice qué ocurrirá al volver a la marca.

```sql
ROLLBACK TO SAVEPOINT recepcion;
SELECT id, cantidad FROM inventario_07_lab ORDER BY id;
COMMIT;
```

La eliminación se deshace: (1, 15), (2, 4). Después de confirmar, una sesión nueva de la misma cuenta de práctica debe ver esas dos filas. Esto no es una restauración de respaldo.

## ¿Cuándo usarlo?

En movimientos que deben confirmarse juntos. Si falla una sentencia, no supongas que Oracle deshizo por sí solo toda la transacción: comprueba y, si el resultado es incorrecto, termina con ROLLBACK antes de salir.

### Practica y comprueba

En una tabla nueva de reservas ficticias, con id y plazas no negativas, confirma dos filas (1, 3) y (2, 5). Suma dos plazas a la primera, marca un punto, retira la segunda, verifica y retrocede. Luego deshaz *toda* la transacción. Predice los dos estados tras cada retroceso.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en Oracle Database pendiente. Los resultados son esperados.

[COMMIT](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/COMMIT.html) · [SAVEPOINT](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/SAVEPOINT.html) · [ROLLBACK](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/ROLLBACK.html)

[← Capítulo 06](06-funciones-estadisticas-y-ventanas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-bloques-plsql-y-variables.md)
