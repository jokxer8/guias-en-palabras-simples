# 04 · Diseña una tabla y comprueba cómo cambia

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Añadir un dato sin reescribir cada turno

El taller empezó guardando nombres y estados; ahora necesita saber cuántos cupos tiene cada turno. Vas a añadir una columna al diseño y comprobar qué pasa con un turno que ya existía.

## ¿Por qué?

Un taller quiere registrar cupos sin perder los turnos que ya tiene.

## ¿Para qué?

Definir información obligatoria y cambiar el diseño de una tabla sin confundirlo con la edición de una fila.

## ¿Cómo?

![Verifica el esquema → Añade la columna → Comprueba la fila](../assets/04-recorrido.svg)

Inspecciona con SHOW CREATE TABLE, agrega una columna con ALTER TABLE y verifica la estructura y los datos. ENUM encaja cuando las opciones son pocas y estables.

**Entorno:** MySQL 8.4, conectado a una base de práctica desechable. Primero ejecuta `SELECT DATABASE();` por separado. Continúa con el resto únicamente si corresponde a tu esquema desechable.

**Antes de ejecutar:** `CREATE TABLE` define la estructura inicial. `DEFAULT` da un valor cuando no se aporta uno y `ENUM` limita los estados a las opciones declaradas. `SHOW CREATE TABLE` muestra cómo se definió la tabla, `ALTER TABLE … ADD COLUMN` añade el dato y `SHOW COLUMNS` inspecciona el resultado. Predice qué estado y cuántos cupos leerás en el turno 101.

```sql
SELECT DATABASE();
-- Continúa solo si es el esquema vacío y desechable que preparaste.
CREATE TABLE guia_turnos (
  id INT PRIMARY KEY,
  nombre VARCHAR(40) NOT NULL,
  estado ENUM('solicitado','confirmado') NOT NULL DEFAULT 'solicitado'
) ENGINE=InnoDB;
INSERT INTO guia_turnos (id, nombre) VALUES (101, 'Probar micrófono');
SHOW CREATE TABLE guia_turnos;
ALTER TABLE guia_turnos ADD COLUMN cupos INT NOT NULL DEFAULT 1;
SHOW COLUMNS FROM guia_turnos;
SELECT id,nombre,estado,cupos FROM guia_turnos;
```

**Resultado esperado:** 101 | Probar micrófono | solicitado | 1. Un ALTER de tabla normal puede confirmar transacciones implícitamente; no uses ROLLBACK como respaldo de cambios de estructura.

## ¿Cuándo usarlo?

Al añadir información o reglas al diseño. Si solo cambia un valor, no necesitas ALTER TABLE.

## Practica y comprueba

Agrega una nota opcional de hasta 60 caracteres y comprueba la fila antigua.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** Revisión documental; no ejecutado en MySQL.

[Referencia técnica](https://dev.mysql.com/doc/refman/8.4/en/alter-table.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 7, 25–27 y 40.

[← Anterior](03-consulta-ordena-y-pagina.md) · [Siguiente →](05-cambia-filas-y-verifica.md)
