# 10 · Limita un rol a los datos que necesita

[Inicio](../README.md) · [← Anterior](09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md) · [Índice](README.md) · [Siguiente →](11-restaura-una-copia-en-una-base-aislada.md)

La biblioteca ficticia quiere mostrar el título de los materiales sin mostrar el contacto. Un rol es una identidad a la que PostgreSQL asigna permisos; no es una tabla ni un dato guardado. Aquí crearemos uno sin inicio de sesión para simular a un lector.

## Antes de escribir

En psql, como dueño de una base desechable con permiso de crear roles, escribe SQL y ciérralo con punto y coma. `BEGIN` inicia una transacción y `ROLLBACK` deshace los cambios. `CREATE ROLE … NOLOGIN` crea un rol que no entra por sí mismo. `GRANT SELECT (titulo) ON TABLE … TO …` concede lectura solo de la columna entre paréntesis; `TO` indica a quién. `SET LOCAL ROLE` simula el rol dentro de esa transacción y `RESET ROLE` vuelve a tu rol inicial. `INSERT INTO … VALUES` agrega la fila; las comillas simples marcan texto y las comas separan valores o columnas. `text` es el tipo para palabras y frases. `FROM` indica la tabla. El símbolo `…` de la explicación representa nombres que debes completar; no se escribe. Usa el esquema predeterminado del laboratorio, al que el rol pueda acceder.

## ¿Por qué?

Ocultar una columna en la pantalla no impide que alguien la consulte por otro medio.

## ¿Para qué?

Para dar al lector el permiso mínimo y comprobarlo antes de usar datos reales.

## ¿Cómo?

![Rol de lectura → Concede una columna → Consulta permitida](../assets/10-limita-un-rol-a-los-datos-que-necesita.svg)

Antes de ejecutar, anota qué resultado esperas en el último paso. Lee los bloques en orden, de preparación a comprobación.

```sql
BEGIN;
CREATE ROLE lector_guias_10 NOLOGIN;
CREATE TABLE material_guias_10 (titulo text, contacto text);
INSERT INTO material_guias_10 VALUES ('Atlas', 'ficticio@example.invalid');
GRANT SELECT (titulo) ON TABLE material_guias_10 TO lector_guias_10;
SET LOCAL ROLE lector_guias_10;
SELECT titulo FROM material_guias_10;
RESET ROLE;
ROLLBACK;
```

Predice qué verá el lector antes de ejecutar: una fila con `Atlas` y ninguna columna de contacto. Después del bloque no queda el rol de práctica ni la tabla. Para verificar el rechazo, sustituye `titulo` por `contacto` solo en el `SELECT` y ejecuta de nuevo; espera un error de permisos y ejecuta `ROLLBACK;` para salir de la transacción fallida.

## ¿Cuándo usarlo?

Cuando un informe necesita parte de la información y no debe recibir acceso completo. Esta práctica no cubre protección criptográfica.

## Práctica

Un centro vecinal necesita mostrar `actividad` pero no `telefono`. Rediseña la tabla y el permiso; predice qué pasa al pedir cada columna.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Validación:** revisión documental. No se ejecutó en PostgreSQL; los resultados indicados son los esperados.

[Referencia oficial](https://www.postgresql.org/docs/current/sql-grant.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/): 20–21.

[← Anterior](09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md) · [Índice](README.md) · [Siguiente →](11-restaura-una-copia-en-una-base-aislada.md)
