# 07 · Operaciones de filas y transacciones

[← Capítulo 06](06-funciones-estadisticas-y-ventanas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Necesitas cliente SQL y una sesión autorizada de Oracle Database de prueba. Usa un esquema desechable y verifica conexión antes de escribir. Para DML desactiva autocommit; no experimentes en producción.

Sin consultar el capítulo anterior: Qué conserva COMMIT? Cómo limitas actualización a ID? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** UPDATE cambia filas, DELETE retira filas, SAVEPOINT crea marca, ROLLBACK TO vuelve a marca y ROLLBACK revierte transacción no confirmada. Desactiva autocommit en laboratorio; DDL puede confirmar.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Una tienda ficticia recibe mercancía. Quiere registrar cinco unidades nuevas, pero alguien anota por error un retiro que no ocurrió. Necesitamos distinguir un cambio pendiente de uno confirmado.

## ¿Por qué?

Una operación puede modificar datos correctamente y aun así ser equivocada para el negocio. La transacción permite decidir si conservamos o deshacemos cambios relacionados antes de confirmarlos.

## ¿Para qué?

Insertar, consultar, actualizar y eliminar filas ficticias de modo controlado, usar un punto de retorno y distinguir qué garantiza COMMIT de lo que hace ROLLBACK.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Cambia datos, verifica las filas y confirma o deshace.](../assets/07-recorrido.svg)

</details>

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

<details>
<summary>Comprueba después de predecir</summary>

Espera una fila, (1, 15). Predice qué ocurrirá al volver a la marca.

</details>

```sql
ROLLBACK TO SAVEPOINT recepcion;
SELECT id, cantidad FROM inventario_07_lab ORDER BY id;
COMMIT;
```

La eliminación se deshace: (1, 15), (2, 4). Después de confirmar, una sesión nueva de la misma cuenta de práctica debe ver esas dos filas. Esto no es una restauración de respaldo.

## ¿Cuándo usarlo?

En movimientos que deben confirmarse juntos. Si falla una sentencia, no supongas que Oracle deshizo por sí solo toda la transacción: comprueba y, si el resultado es incorrecto, termina con ROLLBACK antes de salir.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Confirma ID/cantidad (1,2),(2,3); cambia primera a 4 y revierte. | Solo la fila elegida cambia antes de revertir y luego recupera sus valores confirmados. |
| Intermedio | En tabla nueva, confirma filas (1,5),(2,8), cambia cantidad de primera a 6, guarda marca y elimina segunda; vuelve a marca. | Registra estado tras cada movimiento y tras volver a la marca sin confirmar parcialmente. |
| Difícil | Repite con IDs/cantidad (7,10),(8,4), cambia 7 a12, marca, elimina 8. Simula dos estados tras rollback a marca y total; conserva tabla base sin DDL dentro de transacción. | Muestra estado tras retroceso parcial y total, y conserva las filas base sin DDL ni autocommit. |

[Pistas progresivas](../practicas/07-pistas.md) · [Rectifica tus resultados](../practicas/07-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. UPDATE cambia filas, DELETE retira filas, SAVEPOINT crea marca, ROLLBACK TO vuelve a marca y ROLLBACK revierte transacción no confirmada. Desactiva autocommit en laboratorio. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

En una tabla nueva de reservas ficticias, con id y plazas no negativas, confirma dos filas (1, 3) y (2, 5). Suma dos plazas a la primera, marca un punto, retira la segunda, verifica y retrocede. Luego deshaz *toda* la transacción. Predice los dos estados tras cada retroceso.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en Oracle Database pendiente. Los resultados son esperados.

[COMMIT](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/COMMIT.html) · [SAVEPOINT](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/SAVEPOINT.html) · [ROLLBACK](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/ROLLBACK.html)

[← Capítulo 06](06-funciones-estadisticas-y-ventanas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Tabla ficticia filas 1/3,2/7: cambia 1 a 4, lee y revierte.
- **7 días:** En copia nueva suma 2 a 1, SAVEPOINT, elimina 2, vuelve a marca.
- **30 días:** Comprueba estados inicial/durante/tras marca/rollback total; no DDL ni commits accidentales.

Cuando completes los capítulos 05–08, usa también la [evaluación acumulativa del módulo 2](../evaluaciones/EVALUACIONES.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 08](08-bloques-plsql-y-variables.md).
