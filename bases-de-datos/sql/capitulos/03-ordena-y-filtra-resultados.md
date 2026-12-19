# 03 · Ordena y filtra resultados

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De una lista completa a una lista urgente

Del listado de préstamos solo interesan los de cocina o huerto con hasta tres días. Primero elegiremos filas, como en el capítulo anterior; después las ordenaremos con una regla de desempate.

## ¿Por qué?

Una biblioteca quiere decidir qué libros de cocina o huerto devolver primero. Una lista completa no indica prioridades.

## ¿Para qué?

Elegir filas mediante `WHERE` y fijar el orden con `ORDER BY`, incluso si dos filas tienen la misma prioridad.

## ¿Cómo?

![Filtrar por tema → Filtrar por plazo → Ordenar y desempatar](../assets/03-recorrido.svg)

`IN` acepta cualquiera de las categorías indicadas. `AND` exige también que queden hasta tres días. `ORDER BY dias ASC, id ASC` sitúa primero lo urgente y usa el identificador para desempatar.

Abre una sesión de práctica nueva en SQLite. Ejecuta el bloque completo; la tabla es temporal y no necesitas datos reales.

**Antes de ejecutar:** Lee el filtro de izquierda a derecha: `IN` permite uno de dos temas, `AND` pide además un plazo de tres días o menos, y `ASC` ordena de menor a mayor. Antes de ejecutar, separa las filas descartadas por tema, por plazo y por falta de dato; entre las que queden, decide cuál tiene el ID más bajo.

```sql
CREATE TEMPORARY TABLE prestamos (id INTEGER PRIMARY KEY, tema TEXT, dias INTEGER);
INSERT INTO prestamos VALUES (3,'huerto',2), (1,'cocina',2), (4,'cocina',5),
  (2,'historia',1), (5,'huerto',NULL);
SELECT id, tema, dias FROM prestamos
WHERE tema IN ('cocina', 'huerto') AND dias <= 3
ORDER BY dias ASC, id ASC;
```

**Resultado esperado:** `1 | cocina | 2`, seguido de `3 | huerto | 2`. No entra el préstamo sin plazo: `NULL <= 3` no da verdadero.

## ¿Cuándo usarlo?

Cuando necesitas listados con criterios explícitos y un orden que no cambie por casualidad. Sin `ORDER BY` no hay orden garantizado.

## Practica y comprueba

Invierte solo el desempate. Luego filtra los préstamos de cocina cuyo plazo esté entre dos y cinco días, inclusive.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** Ejecutado en SQLite; coincidieron el ejemplo y las dos consultas de la práctica. No comprobado en otros motores.

[Documentación de SQLite](https://www.sqlite.org/lang_select.html) · [Libro de consulta SQL](https://goalkicker.com/SQLBook/)

[← Anterior](02-nombra-columnas-tipos-y-null.md) · [04 · Agrupa filas y filtra grupos →](04-agrupa-y-filtra-grupos.md)
