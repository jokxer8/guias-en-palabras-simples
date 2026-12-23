# 15 · Práctica avanzada: recuperar el catálogo y verificarlo

[Inicio](../README.md) · [← Anterior](14-practica-intermedia-demanda-por-horario-y-mantenimiento.md) · [Índice](README.md) · [Fin del recorrido](../PLAN-MAESTRO.md)

Imagina que conservas una copia del catálogo de estaciones, pero no sabes si puede reconstruirse. Terminar la guía significa aprender a demostrarlo, no solo tener un archivo. La recuperación se hará exclusivamente entre dos bases nuevas de laboratorio, con datos ficticios y una copia creada por ti.

## Antes de escribir

Necesitas psql, pg_dump, pg_restore y createdb de una versión compatible con el servidor, acceso local de laboratorio autorizado para crear bases y una carpeta de práctica vacía. Si no tienes esos permisos, documenta el procedimiento y detente. Los comandos de creación y copia se ejecutan en la terminal, no dentro de psql. `createdb` crea una base nueva; no restaures sobre otra ya existente. `psql -d nombre` conecta a esa base (`-d` especifica el destino). `SELECT current_database()` devuelve el nombre activo; paréntesis vacíos indican una función sin argumentos. `CREATE TABLE` crea una tabla persistente en la base de práctica, `PRIMARY KEY` impide repetir el identificador. `text` e `integer` guardan texto y enteros. Comas separan columnas y valores; comillas simples delimitan texto; punto y coma termina instrucciones. `ORDER BY` ordena, `COUNT(*)` cuenta filas y `SUM` suma cantidades. `\q` sale de psql. `pg_dump -Fc` crea un archivo personalizado, `-f` nombra el archivo. `pg_restore --list` inspecciona el índice del archivo, no restaura. `--exit-on-error` detiene la restauración ante el primer error; `--no-owner --no-privileges` no reproduce propiedad ni permisos del origen, por lo que la autorización se comprueba aparte. Usa exclusivamente archivos creados por ti; restaurar copias ajenas puede ejecutar código.

## ¿Por qué?

La presencia de un respaldo no demuestra que los datos se puedan recuperar.

## ¿Para qué?

Para recuperar en un destino nuevo y comparar identificadores, valores, filas y totales sin destruir el origen.

## ¿Cómo?

![Origen ficticio → Copia propia → Destino nuevo](../assets/15-practica-avanzada-recupera-el-catalogo-y-verificalo.svg)

En la terminal crea dos bases con nombres libres exclusivamente del laboratorio. Si alguna existe, detente y elige otro par; sustituye todos los nombres de forma coherente. Conéctate al origen y comprueba el nombre antes de ejecutar SQL.

```bash
# Terminal
createdb bicicletas_cierre_origen
createdb bicicletas_cierre_destino
psql -d bicicletas_cierre_origen
```

En psql comprueba primero el nombre. Solo si es el origen previsto, continúa:
```sql
SELECT current_database();
CREATE TABLE estaciones (id integer PRIMARY KEY, nombre text, bicicletas integer);
INSERT INTO estaciones VALUES (1,'Plaza',4), (2,'Río',2), (3,'Norte',0);
SELECT id, nombre, bicicletas FROM estaciones ORDER BY id;
SELECT COUNT(*), SUM(bicicletas) FROM estaciones;
```
Sal con `\q`. Guarda las dos salidas. En la terminal, estando en una carpeta nueva y vacía:
```bash
pg_dump -Fc -f estaciones_cierre.dump bicicletas_cierre_origen
pg_restore --list estaciones_cierre.dump
pg_restore --exit-on-error --no-owner --no-privileges -d bicicletas_cierre_destino estaciones_cierre.dump
psql -d bicicletas_cierre_destino
```
Si hay cualquier error, no repitas sobre un destino parcialmente restaurado: reserva otro destino nuevo y conserva la evidencia. En psql, confirma que el nombre corresponde al destino y ejecuta:
```sql
SELECT current_database();
SELECT id, nombre, bicicletas FROM estaciones ORDER BY id;
SELECT COUNT(*), SUM(bicicletas) FROM estaciones;
```


Ambos listados deben contener exactamente las tres filas ordenadas, con sus mismos identificadores, nombres y cantidades: 3 filas, 6 bicicletas. Los nombres de base sí deben ser distintos. Un total igual por sí solo no prueba identidad de filas. Si el archivo no se abre, el destino tiene otra tabla o la comparación difiere, la restauración no está confirmada. Conserva la copia y el registro de errores; no uses opciones de limpieza o sustitución.

## ¿Cuándo usarlo?

Cuando quieres ensayar recuperación sin poner en riesgo una base en funcionamiento. Esto demuestra solo la recuperación ensayada del catálogo ficticio, no roles, otros servicios ni disponibilidad.

## Práctica

Repite con otro par de bases nuevas, estaciones Museo 1, Parque 0, Puerto 5 y Jardín 3, identificadores 11 a 14. Verifica catálogo y total, y genera un segundo listado de estaciones con más de una bicicleta en ambas bases. Explica qué permisos no se copiaron y qué prueba adicional necesitarías para acreditar un rol de lectura. No borres bases ni cambies permisos reales.

[Pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Validación:** revisión documental; ejecución en el motor y verificación del entorno pendientes. Los resultados descritos son esperados, no medidos.

[pg_dump](https://www.postgresql.org/docs/18/app-pgdump.html) · [pg_restore](https://www.postgresql.org/docs/18/app-pgrestore.html) · [createdb](https://www.postgresql.org/docs/18/app-createdb.html).

[← Anterior](14-practica-intermedia-demanda-por-horario-y-mantenimiento.md) · [Índice](README.md) · [Fin del recorrido](../PLAN-MAESTRO.md)
