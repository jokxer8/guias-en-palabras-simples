# 09 · Edita y revierte en una transacción

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar

Corriges el estado de un préstamo y retiras un registro de ejemplo. Antes de hacer permanente el cambio, quieres ver si afectó justo a los registros previstos. La transacción te deja comprobar y luego deshacer ambos cambios juntos.

Escribe las sentencias en el cuadro de consultas de una conexión SQLite desechable, no en la terminal de Windows ni en un archivo de datos.

### Las piezas que vas a usar

- **`BEGIN`, `ROLLBACK` y `COMMIT`.** Una transacción agrupa cambios. `BEGIN` la abre; `ROLLBACK` deshace lo que hiciste dentro y la cierra. `COMMIT` sería conservar los cambios; hoy no lo usaremos.
- **`UPDATE … SET`.** `UPDATE` elige la tabla; `SET` indica columna y valor nuevo. Aquí `=` asigna, pero en `WHERE id = 1` compara el identificador.
- **`DELETE FROM`.** Quita filas de la tabla sin quitar sus columnas. `WHERE` limita qué filas; para cambiar o quitar una sola, verifica primero el identificador. Sin `WHERE` podrías afectar todas.
- **Preparación y signos.** `CREATE TEMP TABLE` e `INSERT INTO … VALUES` crean y llenan el ejemplo aislado, como en el capítulo 08. Paréntesis agrupan, las comas separan columnas o valores, las comillas marcan texto y `;` cierra una sentencia. `SELECT … ORDER BY` comprueba las filas en orden.

## ¿Por qué?

Una consulta de verificación puede revelar que cambiaste una fila equivocada. Revisar antes de confirmar simplifica corregir el error.

## ¿Para qué?

Distinguir una edición, una eliminación y su reversión mirando el estado de la misma tabla en tres momentos.

## ¿Cómo?

![Comprueba la fila → Cambia y observa → Deshaz y vuelve a leer](../assets/09-recorrido.svg)

1. Prepara las filas en una conexión SQLite nueva. Lee la consulta previa: debe señalar el registro que esperas cambiar.
2. Abre la transacción, modifica el primer registro y elimina el segundo. Mira qué queda antes del `ROLLBACK` y qué vuelve después.

~~~sql
CREATE TEMP TABLE prestamos (
  id INTEGER PRIMARY KEY,
  estado TEXT NOT NULL
);
INSERT INTO prestamos (id, estado)
VALUES (1, 'pendiente'), (2, 'devuelto');
SELECT id, estado FROM prestamos WHERE id = 1;
BEGIN;
UPDATE prestamos SET estado = 'devuelto' WHERE id = 1;
DELETE FROM prestamos WHERE id = 2;
SELECT id, estado FROM prestamos ORDER BY id;
ROLLBACK;
SELECT id, estado FROM prestamos ORDER BY id;
~~~

**Resultado esperado:** Primero `1 | pendiente`. Dentro de la transacción queda solo `1 | devuelto`. Al terminar recuperas `1 | pendiente` y `2 | devuelto`.

**Si no coincide:** Si la herramienta ya tiene una transacción abierta y `BEGIN` falla, detente y usa una conexión de práctica nueva, no una sesión que contenga otros cambios.

## ¿Cuándo usarlo?

Al comprobar actualizaciones y retiros en datos desechables. `DROP` quita la tabla y `TRUNCATE` vacía toda la tabla en motores que lo tienen, no son equivalentes a borrar una fila; SQLite no ofrece `TRUNCATE`. Las eliminaciones en cascada pueden afectar filas relacionadas; aquí no las necesitas.

## Practica y comprueba

Prueba lo contrario: cambia el préstamo 2 a «revisar» sin tocar el 1. Describe qué ves dentro de la transacción y qué deberá volver después de deshacer.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Validación:** Ejecutado en SQLite 3.55.0 en memoria; cinco resultados comprobados (ejemplo y práctica). No se probó en otros motores.

[Transacciones (SQLite)](https://www.sqlite.org/lang_transaction.html) · [UPDATE (SQLite)](https://www.sqlite.org/lang_update.html) · [DELETE (SQLite)](https://www.sqlite.org/lang_delete.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 19,29–33,56.

[← Anterior](08-crea-y-puebla-tablas-de-practica.md) · [Ordena y detecta duplicados →](10-ordena-y-detecta-duplicados.md)
