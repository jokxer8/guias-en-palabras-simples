# 11 · Respalda y restaura una copia

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Un respaldo merece confianza cuando puedes recuperar los datos en otro lugar. Aquí se usa un catálogo ficticio y un destino vacío.

### Antes de escribir

`mysqldump` escribe instrucciones SQL para reconstruir las tablas; `mysql` las lee. `-u alumno` elige el usuario de laboratorio y `-p` lo solicita sin poner su contraseña en el comando. `>` guarda la salida en un archivo (puede sobrescribirlo); `<` lee el archivo. Estas flechas pertenecen a la terminal Bash, no al cliente SQL.

![Genera un respaldo → Restaura en otro esquema → Compara las filas](../assets/11-recorrido.svg)

## ¿Por qué?

Una restauración aislada comprueba la utilidad de la copia sin pisar el origen.

## ¿Para qué?

Exportar una base pequeña, importarla en otra y comparar sus resultados.

## ¿Cómo?

1. En el cliente SQL local prepara dos bases nuevas (origen ficticio y destino vacío). En otra terminal Bash ejecuta los dos comandos del ejemplo, usando un nombre de archivo que no exista.
2. Antes de ejecutar las consultas, anota qué resultado esperas y por qué.
3. Ejecuta el bloque en el orden indicado; compara con el resultado esperado.

```sql
CREATE DATABASE copia_origen;
CREATE DATABASE copia_prueba;
USE copia_origen;
CREATE TABLE equipos (id INT, nombre VARCHAR(50));
INSERT INTO equipos VALUES (1,'Radio'),(2,'Proyector');
```

Antes del bloque de terminal, ten presentes los dos nombres: `copia_origen` se lee y `copia_prueba` recibe las tablas. Ejecuta la segunda línea solo si la primera termina sin error.

```bash
mysqldump -u alumno -p copia_origen > aula-copia.sql
mysql -u alumno -p copia_prueba < aula-copia.sql
```

En ambas bases, `SELECT id,nombre FROM equipos ORDER BY id;` debe devolver 1/Radio y 2/Proyector. Si falla el volcado, no importes el resultado: revisa el error y los permisos.

## ¿Cuándo usarlo?

Antes de considerar probado un respaldo o practicar una migración sin alterar datos originales.

## Practica y comprueba

Añade un tercer equipo al origen tras restaurar. Predice qué cambia y comprueba si el destino sigue igual.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Validación:** Revisión documental con el manual oficial de MySQL 8.4. Ejecución pendiente.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/mysqldump-sql-format.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 47–52,58; alta disponibilidad solo panorama.

[← Anterior](10-diagnostica-una-base-local.md) · [Siguiente →](12-crea-una-cuenta-con-acceso-de-lectura.md)
