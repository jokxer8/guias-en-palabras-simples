# 08 · Crea y puebla tablas de práctica

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar

Un club presta materiales. Antes de contar los préstamos debes decidir qué guardará cada fila. Aquí creas una tabla temporal, anotas dos materiales y añades una columna de ubicación sin borrar las filas existentes.

Escribe las sentencias en el cuadro de consultas de una conexión SQLite desechable, no en la terminal de Windows ni en un archivo de datos.

### Las piezas que vas a usar

- **`CREATE TEMP TABLE`.** `CREATE` crea; `TEMP` limita la tabla a esta conexión; `TABLE` indica que vas a guardar filas. SQLite abre una base con un archivo o en memoria; no necesita `CREATE DATABASE` para este ejercicio.
- **Columnas y reglas.** Entre paréntesis escribes la lista de columnas; las comas las separan. `INTEGER` representa enteros y `TEXT`, palabras. `PRIMARY KEY` identifica cada fila; `NOT NULL` exige que se anote un valor.
- **`INSERT INTO … VALUES`.** `INTO` señala la tabla. La lista de columnas indica dónde va cada dato; `VALUES` contiene una lista de valores entre paréntesis por cada fila. Las comas separan columnas y filas según dónde estén.
- **`ALTER TABLE … ADD COLUMN`.** Cambia la estructura de la tabla y añade una columna. Como aquí no das valor inicial, las filas previas quedan con `NULL` en esa columna.
- **Consulta y signos.** `SELECT` elige qué mostrar; `FROM` de qué tabla; `ORDER BY` fija el orden. Las comillas simples rodean texto y cada punto y coma cierra una sentencia.

## ¿Por qué?

La estructura evita que cada persona anote cosas distintas: un código único permite encontrar un material sin depender de cómo escribieron su nombre.

## ¿Para qué?

Crear una tabla aislada, cargar ejemplos y comprobar por separado el contenido y una columna nueva.

## ¿Cómo?

![Define las columnas → Añade filas → Comprueba la ubicación](../assets/08-recorrido.svg)

1. Crea las columnas y añade las dos filas. Sigue el orden entre la lista de columnas y cada par de valores.
2. Añade una ubicación. Antes del último `SELECT`, predice si cambió el número de filas y qué dato aparecerá cuando no se haya anotado una ubicación.

~~~sql
CREATE TEMP TABLE materiales (
  id INTEGER PRIMARY KEY,
  nombre TEXT NOT NULL
);
INSERT INTO materiales (id, nombre)
VALUES (1, 'Cuerda'), (2, 'Brújula');
ALTER TABLE materiales ADD COLUMN ubicacion TEXT;
SELECT id, nombre, ubicacion FROM materiales ORDER BY id;
~~~

**Resultado esperado:** Dos filas: `1 | Cuerda | NULL` y `2 | Brújula | NULL`. Tu herramienta puede mostrar una celda vacía para `NULL`; la fila sigue existiendo.

**Si no coincide:** Si dice que la tabla ya existe, estás en la misma conexión después de crearla. Usa una sesión nueva para reiniciar; no borres tablas de trabajo.

## ¿Cuándo usarlo?

Al diseñar una maqueta de datos o comprobar qué cambia al añadir una columna. La creación de bases y el ciclo de vida de tablas temporales varían por motor.

## Practica y comprueba

En la misma conexión, añade el material 3, «Linterna», con ubicación «Estante B». Antes de consultar, predice cuántos materiales tienen ubicación registrada.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** Ejecutado en SQLite 3.55.0 en memoria; dos resultados comprobados (ejemplo y práctica). No se probó en otros motores.

[CREATE TABLE (SQLite)](https://www.sqlite.org/lang_createtable.html) · [ALTER TABLE (SQLite)](https://www.sqlite.org/lang_altertable.html) · [INSERT (SQLite)](https://www.sqlite.org/lang_insert.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 20–21,25–26,49.

[← Anterior](07-pregunta-si-existe-una-fila.md) · [Edita y revierte en una transacción →](09-edita-y-revierte-en-una-transaccion.md)
