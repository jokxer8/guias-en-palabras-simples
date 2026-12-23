# 13 · Práctica fácil: lista préstamos

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Llegamos a la primera práctica integradora. Una biblioteca quiere ordenar su lista de préstamos por fecha y por ID. Antes de añadir consultas más complejas, vamos a comprobar que entendemos columnas, filtros, orden y totales.

### Antes de escribir

`SELECT` indica las columnas, `FROM` la tabla, `WHERE` conserva filas, y `ORDER BY fecha,id` ordena primero por fecha y desempata por ID. Las fechas de este ejercicio se guardan como texto con formato año-mes-día para que su orden alfabético coincida con el cronológico. `COUNT(*)` cuenta filas del conjunto, y `GROUP BY` reúne filas por estado. El asterisco cuenta todas las filas; la coma separa columnas. `CREATE TABLE` y `INSERT ... VALUES` fueron enseñados en el capítulo 08. Los paréntesis agrupan los valores de cada fila.

![Elige columnas → Filtra y ordena → Comprueba conteos](../assets/13-recorrido.svg)

## ¿Por qué?

Una lista estable permite detectar préstamos y revisar el mismo resultado sin depender del orden de inserción.

## ¿Para qué?

Construir una consulta, comprobar el filtro, el desempate y los totales. Es el primer repaso general, no una operación de producción.

## ¿Cómo?

Prepara otra sesión SQLite vacía y anota los IDs esperados antes de ejecutar cada bloque.

```sql
CREATE TABLE prestamos(id INTEGER, estado TEXT, fecha TEXT);
INSERT INTO prestamos VALUES (1,'abierto','2026-12-02'),(2,'cerrado','2026-12-01'),(3,'abierto','2026-12-01');
SELECT id,fecha FROM prestamos WHERE estado='abierto' ORDER BY fecha,id;
SELECT estado,COUNT(*) FROM prestamos GROUP BY estado ORDER BY estado;
```

El listado abierto contiene 3 y 1, en ese orden; el resumen contiene abierto/2 y cerrado/1. Si los IDs parecen invertidos, revisa la primera columna del ORDER BY. Si el total no coincide, lee toda la tabla antes de corregir.

## ¿Cuándo usarlo?

Cuando necesitas un informe simple que otra persona pueda verificar.

## Practica y comprueba

Añade 4/abierto/2026-12-01 y 5/cerrado/2026-12-02. Sin copiar el ejemplo literalmente, construye un listado por estado y ordena por fecha e ID. ¿Qué IDs salen para abierto y cerrado? Cuenta cada grupo. Conserva la consulta y sus resultados como evidencia.

### Repaso de toda la ruta

Además del listado, resuelve estos retos breves. Si todavía no dominas alguno, vuelve al bloque indicado. Las tareas administrativas son propuestas de laboratorio, no instrucciones para tocar datos reales.

| Reto | Capítulos | Entrega esperada |
|---|---|---|
| S1 | 01–04 | Explica por qué NULL no equivale a cero; conserva solo préstamos abiertos y calcula cuántos hay. |
| S2 | 05–07 | Una tabla de lectores incluye a Ana sin préstamos. Explica cómo unir dos listas sin repetir y cómo conservar a Ana; elige una comprobación de existencia. |
| S3 | 08–10 | En una base desechable, añade un préstamo, ensaya un cambio y revierte la transacción. Si aparecen dos filas con el mismo ID, explica cómo ordenar para elegir una sin borrarlas. |
| S4 | 11–12 | Propón una vista de préstamos abiertos, un índice para el filtro y un parámetro de estado. Indica qué permiso necesita una cuenta de lectura. |

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Validación:** Ocho resultados comprobados en SQLite 3.55.0 mediante enlace de parámetros y consultas en memoria; revisión documental de la CLI y otros motores.

[Documentación oficial](https://www.sqlite.org/lang_select.html) · [Referencia complementaria](https://goalkicker.com/SQLBook/) · [Índice GoalKicker](https://goalkicker.com/SQLBook/).

[← Anterior](12-consulta-con-parametros-y-permisos-minimos.md) · [Siguiente →](14-practica-intermedia-informes-multi-tabla.md)
