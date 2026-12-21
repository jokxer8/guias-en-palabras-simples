# 09 · Exporta un CSV y separa la entrada de la consulta

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

El equipo de la estación pide una hoja con los puntos que tienen cierta cantidad de plazas libres. La consulta define qué filas entran; el CSV solo cambia cómo se guardan. Aprenderás a cambiar el dato que pide el informe sin volver a construir la consulta.

## Las piezas que vas a usar

- Un **parámetro** es un lugar reservado para un dato. `PREPARE ... (integer) AS` da nombre a la consulta y declara que recibe un entero. `$1` es su primer dato; `EXECUTE ... (2)` le entrega 2. Esto sirve en esta sesión de PostgreSQL; en una aplicación se usa la función de parámetros del controlador.
- `>=` significa «mayor o igual». `VALUES` aporta filas inventadas; dentro de cada paréntesis las comas separan columnas y entre paréntesis separan filas. Las comillas simples señalan texto. `ORDER BY` fija el orden.
- `\copy` empieza con barra invertida porque es una orden de **psql**, no una instrucción SQL que enviaría cualquier editor. `TO` indica el archivo de salida del equipo donde corre psql. `FORMAT csv` separa campos en un CSV y `HEADER true` añade sus nombres en la primera línea. Escribe la orden completa en una sola línea y sin punto y coma.

## ¿Por qué?

Porque la misma regla puede servir para varios informes y porque una pantalla no siempre es el mejor lugar para compartir un resultado.

## ¿Para qué?

Para exportar dos columnas desde psql y entender qué enviaría una aplicación como parámetro. No necesitas instalar Java ni programar una app para esta práctica.

![Elige filas con un parámetro → Ordena el resultado → Exporta al equipo cliente](../assets/09-recorrido.svg)

## ¿Cómo?

Desde psql, en una carpeta de práctica donde puedas escribir y sin un archivo llamado `estaciones-lab09.csv`, prepara los datos y la regla. Antes de ejecutar con el valor 2, identifica si el límite incluye Norte.

~~~sql
CREATE TEMP TABLE estaciones_lab09 (nombre text, plazas integer);
INSERT INTO estaciones_lab09 VALUES ('Norte', 2), ('Este', 0), ('Sur', 4);
PREPARE minimo_plazas_lab09 (integer) AS
  SELECT nombre, plazas FROM estaciones_lab09 WHERE plazas >= $1 ORDER BY nombre;
EXECUTE minimo_plazas_lab09 (2);
~~~

Deben verse **Norte, 2** y **Sur, 4**. El archivo de exportación usará el mismo criterio con el valor fijo 2. Ejecuta la orden en psql, no la escribas en una celda del CSV.

~~~text
\copy (SELECT nombre, plazas FROM estaciones_lab09 WHERE plazas >= 2 ORDER BY nombre) TO 'estaciones-lab09.csv' WITH (FORMAT csv, HEADER true)
~~~

Abre el archivo con un editor de texto. Debe empezar por `nombre,plazas`, seguido de `Norte,2` y `Sur,4`. Si no se creó, revisa la carpeta desde la que abriste psql y sus permisos. No usaste la carpeta del servidor.

**Puente a una app:** un formulario enviaría el mínimo como dato al controlador; enviaría el texto de la consulta por separado. La forma de escribir el marcador depende del controlador: por ejemplo, una API de PostgreSQL como libpq admite `$1` con valores separados. No pegues la entrada de un formulario en el texto SQL.

## ¿Cuándo usarlo?

Usa un CSV para entregar un resultado tabular; usa parámetros para repetir una consulta con datos distintos. El CSV no es un respaldo de permisos, tipos y reglas del motor.

## Practica y comprueba

Sin copiar el archivo anterior, predice qué filas sobrevivirían con mínimo 3. Comprueba ese filtro con la consulta preparada y exporta el caso en un archivo nuevo. Conserva el encabezado y compara el recuento con la consulta.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Validación:** Revisión documental con las referencias siguientes. Ejecución en PostgreSQL pendiente.

[psql y \copy](https://www.postgresql.org/docs/current/app-psql.html) · [PREPARE](https://www.postgresql.org/docs/current/sql-prepare.html) · [Parámetros en libpq](https://www.postgresql.org/docs/current/libpq-exec.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), 17 (exportación), 25 (acceso desde código) y 26 (puente a un cliente Java, sin instalar ni conectar uno).

[← Anterior](08-calcula-el-estado-con-un-disparador.md) · [Siguiente →](10-limita-un-rol-a-los-datos-que-necesita.md)
