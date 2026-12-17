# 02 · Rectifica tu solución

[Volver al capítulo](../capitulos/02-elige-tipos-exactos-y-booleanos.md)

```sql
WITH estaciones(nombre, tarifa, abierta) AS (
  VALUES ('Centro', 1.20::numeric(5,2), true),
         ('Parque', 0.80::numeric(5,2), false),
         ('Río',    1.00::numeric(5,2), NULL::boolean)
)
SELECT nombre, tarifa FROM estaciones WHERE abierta IS FALSE;
```

**Comprobación esperada:** Una fila: Parque, 0.80. Río no está confirmada como cerrada. IS NOT TRUE sí incluiría a Río; esa condición responde otra pregunta.
