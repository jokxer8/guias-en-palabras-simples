# 03 · Consulta con alias, orden y paginación

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](02-tipos-conversiones-y-texto-unicode.md)

## Una página de piezas que respeta el presupuesto

La primera pantalla solo tiene dos lugares. Vas a decidir qué piezas entran, en qué orden se muestran y qué parte de la lista corresponde a cada página.

## ¿Por qué?

Un catálogo necesita mostrar las piezas que cumplen el presupuesto. Si dos piezas tienen el mismo precio, usar solo ese precio para ordenar no garantiza cuál se verá primero.

## ¿Para qué?

Usa `WHERE` para elegir filas, `AS` para poner nombres legibles al resultado y `ORDER BY` con un identificador único para desempatar. `OFFSET` indica cuántas filas saltar y `FETCH NEXT` cuántas devolver.

## ¿Cómo?

![Filas de origen → filtro → orden con desempate → página](../assets/03-recorrido.svg)

Ejecuta esta consulta en SQL Server 2012 o posterior. Las filas de `VALUES` existen solo dentro de la consulta.

**Antes de ejecutar:** `VALUES` prepara un minicatálogo de prueba en la consulta; `v` es su nombre abreviado. Aplica `WHERE` a los precios originales, ordena por precio e ID, y usa `OFFSET` y `FETCH NEXT` para leer la página. Antes de ejecutar, saca del papel lo que excede 25.00 y decide cuál de las dos piezas de 12.00 tiene prioridad.

```sql
SELECT v.id, v.pieza AS nombre_pieza, v.precio AS precio_lista
FROM (VALUES
    (101, N'Piñón', 24.50),
    (102, N'Tuerca', 12.00),
    (103, N'Arandela', 12.00),
    (104, N'Resorte', 31.00)
) AS v(id, pieza, precio)
WHERE v.precio <= 25.00
ORDER BY precio_lista, v.id
OFFSET 0 ROWS FETCH NEXT 2 ROWS ONLY;
```

**Comprueba:** en la primera página aparecen los identificadores **102 y 103**, en ese orden. La pieza 104 no entra por precio. El alias `precio_lista` se puede usar en `ORDER BY`, pero en `WHERE` usa la columna de origen `v.precio`: ahí todavía no se ha definido el alias de la lista de selección.

## ¿Cuándo usarlo?

En listados que muestran porciones de una consulta. Un orden único resuelve empates en datos fijos; si los registros cambian entre páginas, pueden aparecer saltos o repeticiones incluso con desempate.

### Practica y comprueba

Pasa a la página 2 sin tocar el filtro ni el orden. Explica por qué solo aparece una fila, aunque solicitaste hasta dos.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** revisión documental; ejecución pendiente en SQL Server.

[ORDER BY, OFFSET y FETCH en T-SQL](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-order-by-clause-transact-sql) · [Orden lógico de SELECT](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql) · [04 · Guarda una fecha y clasifica un plazo →](04-variables-fechas-y-decisiones.md)
