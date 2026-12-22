# 11 · Restaura una copia en una base aislada

[Inicio](../README.md) · [← Anterior](10-limita-un-rol-a-los-datos-que-necesita.md) · [Índice](README.md) · [Siguiente →](12-distingue-disponibilidad-respaldo-y-acceso-remoto.md)

Una copia no demuestra recuperación por sí sola. En un servidor de laboratorio haremos una copia lógica de un inventario ficticio y la abriremos en otra base, sin tocar la original.

## Antes de escribir

Escribe los comandos en la terminal del sistema, no dentro de psql. Usa un directorio desechable, dos nombres de base que no existan y una cuenta de laboratorio que tenga permiso para crearlas. `createdb` crea una base. `psql -d` elige la base y `-c` pasa una instrucción SQL encerrada en comillas dobles; dentro, las comillas simples encierran texto SQL. En SQL `CREATE TABLE` define columnas y sus tipos, `INSERT … VALUES` agrega filas y `ORDER BY` ordena por la columna indicada. `pg_dump -Fc` produce un archivo de formato personalizado y `-f` elige el archivo. `pg_restore -d` restaura el archivo nombrado al final en la base indicada. `integer` guarda números enteros y `text` guarda palabras. Las comas separan columnas, valores o filas; los paréntesis agrupan la definición o una fila.

## ¿Por qué?

El éxito de la copia y la recuperación de sus datos son cosas distintas.

## ¿Para qué?

Para comprobar que una copia puede levantar un catálogo en otro destino sin tocar el origen.

## ¿Cómo?

![Base de origen → Archivo de copia → Base aislada](../assets/11-restaura-una-copia-en-una-base-aislada.svg)

Antes de ejecutar, anota qué resultado esperas en el último paso. Lee los bloques en orden, de preparación a comprobación.

```bash
createdb guias_origen_11
createdb guias_restaurada_11
psql -d guias_origen_11 -c "CREATE TABLE cajas (id integer, nombre text); INSERT INTO cajas VALUES (1, 'Mapa'), (2, 'Cuaderno');"
pg_dump -Fc -f cajas-guias-11.dump guias_origen_11
pg_restore -d guias_restaurada_11 cajas-guias-11.dump
psql -d guias_restaurada_11 -c "SELECT id, nombre FROM cajas ORDER BY id;"
```

La consulta debe devolver `1 | Mapa` y `2 | Cuaderno`. Si `createdb` dice que ya existe una base o cualquier comando falla, detente: no restaures sobre una base existente. Guarda el resultado de la consulta como evidencia, no solo que se creó el archivo.

## ¿Cuándo usarlo?

Antes de depender de un respaldo para recuperar un servicio o entregar datos a otro entorno aislado.

## Práctica

Agrega una tercera fila ficticia antes de la copia. Predice qué verá una restauración de la copia anterior frente a una nueva copia en otro destino vacío.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Validación:** revisión documental. No se ejecutó en PostgreSQL; los resultados indicados son los esperados.

[Referencia oficial](https://www.postgresql.org/docs/current/app-pgrestore.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/): 23–24.

[← Anterior](10-limita-un-rol-a-los-datos-que-necesita.md) · [Índice](README.md) · [Siguiente →](12-distingue-disponibilidad-respaldo-y-acceso-remoto.md)
