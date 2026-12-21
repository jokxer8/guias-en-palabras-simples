# 10 · Diagnostica una base local

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Si una consulta dice que no encuentra una tabla, primero comprueba a qué base está conectada tu sesión.

### Antes de escribir

En el cliente SQL, `SELECT DATABASE()` devuelve el nombre de la base actual o `NULL` si no hay una seleccionada. `USE nombre` elige la base de esta sesión; no renombra ni mueve datos. `SHOW TABLES` muestra nombres visibles. `SHOW COLUMNS FROM tabla` muestra la estructura. El punto y coma finaliza cada instrucción.

![Identifica la base → Lista las tablas → Inspecciona columnas](../assets/10-recorrido.svg)

## ¿Por qué?

Evita hacer cambios en la base equivocada cuando el problema es el contexto.

## ¿Para qué?

Reconocer la base activa, sus tablas y sus columnas sin tocar los datos.

## ¿Cómo?

1. En servidor local desechable, crea un esquema nuevo con permiso y copia las instrucciones al cliente SQL (no al intérprete del sistema). Ejecuta una línea a la vez.
2. Antes de ejecutar las consultas, anota qué resultado esperas y por qué.
3. Ejecuta el bloque en el orden indicado; compara con el resultado esperado.

```sql
CREATE DATABASE aula_diagnostico;
USE aula_diagnostico;
CREATE TABLE materiales (id INT, nombre VARCHAR(50));
SELECT DATABASE();
SHOW TABLES;
SHOW COLUMNS FROM materiales;
```

Espera `aula_diagnostico`, luego `materiales`, luego `id` y `nombre`. `INT` representa enteros y `VARCHAR(50)` texto de longitud variable hasta 50 caracteres.

## ¿Cuándo usarlo?

Al abrir otra sesión, comparar dos entornos de práctica o confirmar un nombre antes de diagnosticar.

## Practica y comprueba

Crea una tabla `salones` con una columna `capacidad`. Comprueba que aparece sin dejar de ver `materiales`.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Validación:** Revisión documental con el manual oficial de MySQL 8.4. Ejecución pendiente.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/show-tables.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 28–29,36,38,41,43–44,46,55–56,68–69.

[← Anterior](09-reutiliza-consultas-y-lee-json.md) · [Siguiente →](11-respalda-y-restaura-una-copia.md)
