# 01 · Ubícate en una sesión de psql

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Dos maneras de preguntar dónde estás

El nombre «estaciones» podría aparecer en más de una base. Aprenderás a confirmar qué base tienes abierta y con qué rol (la identidad con la que estás trabajando) antes de consultar una tabla.

## ¿Por qué?

En el laboratorio de bicicletas, dos bases pueden tener una tabla que se llama estaciones. El nombre de la tabla no te dice en qué base estás.

## ¿Para qué?

Leer la base y el rol de la sesión antes de trabajar.

## ¿Cómo?

![Terminal psql → sesión → base y rol](../assets/01-recorrido.svg)

Abre `psql` contra una base de práctica ya configurada. Dentro del cliente, `\conninfo` describe la conexión y no es SQL; se escribe solo en su línea, sin punto y coma. La segunda línea sí es SQL, termina con punto y coma y también puede ejecutarse en un cliente gráfico.

**Antes de ejecutar:** Lee cada línea como una pregunta distinta: `\conninfo` se la haces al cliente; `SELECT` se la haces al servidor. Antes de ejecutar, anota el nombre de la base que crees haber abierto y el rol que esperas. Si no coincide, revisa la conexión en vez de empezar a modificar datos.

```text
\conninfo
SELECT current_database() AS base_actual, current_user AS rol_efectivo;
```

**Resultado esperado:** La primera línea describe la conexión. La segunda muestra, por ejemplo, bicicletas_lab y un rol de práctica. No esperes esos nombres si en tu instalación los elegiste distintos.

## ¿Cuándo usarlo?

Al abrir psql o al comparar dos entornos. El comando del cliente es útil por terminal; la consulta SQL sirve también en aplicaciones que conectan a PostgreSQL.

### Practica y comprueba

Anota la base y el rol efectivo. Si tienes acceso a otra base de laboratorio del mismo servidor, abre otra sesión y repite la consulta.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** Revisión documental con la referencia oficial. Ejecución en el motor o consola correspondiente pendiente.

[Referencia oficial](https://www.postgresql.org/docs/18/app-psql.html) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente:** [02 · Elige tipos exactos y booleanos](02-elige-tipos-exactos-y-booleanos.md).
