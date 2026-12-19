# 02 · Elige tipos exactos y booleanos

[← Anterior](01-ubicate-en-una-sesion-de-psql.md) · [Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](03-tiempo-zonas-e-intervalos.md)

## Una tarifa se suma; un estado se confirma

Una estación puede estar abierta, cerrada o sin revisar. Además, cada ajuste de tarifa necesita conservar sus decimales. Verás cómo representar ambos datos y hacerles preguntas distintas.

## ¿Por qué?

Una tarifa y el estado de una estación representan cosas distintas. Guardarlos como textos dificulta calcular la tarifa o distinguir una estación cerrada de otra cuyo estado aún no se verificó.

## ¿Para qué?

Elegir un decimal exacto para importes y un booleano para estados, sin confundir NULL con false.

## ¿Cómo?

![Tarifa exacta → Estado de estación → Decisión explícita](../assets/02-recorrido.svg)

Abre una sesión en la base de práctica del capítulo anterior. Este ejemplo no crea ni modifica tablas.

En numeric(5,2), 5 es la cantidad total de dígitos y 2 son decimales: caben hasta tres dígitos antes del punto. numeric evita la aproximación binaria de real o double precision. NULL representa que no sabemos el estado. IS TRUE solo confirma valores true; IS NULL detecta el dato desconocido.

**Antes de ejecutar:** `WITH` da nombre a unos datos de ejemplo válidos durante la consulta y `VALUES` escribe las filas de prueba. `::` indica una conversión de tipo: `numeric(5,2)` conserva decimales exactos y `boolean` representa verdadero o falso, con `NULL` si aún no hay información. Antes de ejecutar, calcula el ajuste de Río y distingue «está abierta» de «todavía no sabemos».

```sql
WITH estaciones(nombre, tarifa, abierta) AS (
  VALUES ('Centro', 1.20::numeric(5,2), true),
         ('Parque', 0.80::numeric(5,2), false),
         ('Río',    1.00::numeric(5,2), NULL::boolean)
)
SELECT nombre, tarifa + 0.10::numeric AS tarifa_ajustada,
       abierta IS TRUE AS confirmada_abierta,
       abierta IS NULL AS pendiente
FROM estaciones
ORDER BY nombre COLLATE "C";
```

**Resultado esperado:** Centro: 1.30, true, false. Parque: 0.90, false, false. Río: 1.10, false, true. psql puede mostrar t/f para booleanos.

## ¿Cuándo usarlo?

Usa numeric para importes que requieren precisión decimal. Usa boolean para un estado de sí/no; decide si tu regla admite además un estado desconocido.

### Practica y comprueba

Devuelve únicamente la estación confirmada como cerrada. Conserva nombre y tarifa original en la salida.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** contraste documental; ejecución pendiente en un servidor PostgreSQL.

[Tipos numéricos](https://www.postgresql.org/docs/18/datatype-numeric.html) · [Booleanos](https://www.postgresql.org/docs/18/datatype-boolean.html) · [Predicados de comparación](https://www.postgresql.org/docs/18/functions-comparison.html) · [Índice de referencia GoalKicker, capítulo 2](https://goalkicker.com/PostgreSQLBook/)
