# 07 · Organiza consultas con CTE y ventanas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## ¿Por qué?

En un informe necesitas tanto ver cada venta como entender su posición dentro de un grupo. Una suma por grupo ocultaría el detalle.

## ¿Para qué?

Una CTE (`WITH`) nombra un paso para esa consulta. Una ventana agrega información sin fusionar las filas. Una CTE recursiva genera una cadena mediante un inicio, un avance y un límite.

## ¿Cómo?

![Nombra el conjunto → Numera por zona → Filtra en otro paso](../assets/07-recorrido.svg)

Copia cada consulta en `psql`. La ventana `PARTITION BY` separa zonas y `ORDER BY monto DESC, id` desempata para dar un orden estable. La recursión en este ejemplo solo cuenta hasta tres.

```sql
WITH ventas(id,zona,monto) AS (
  VALUES (1,'norte',20),(2,'norte',50),(3,'sur',12)
)
SELECT id,zona,monto,
       ROW_NUMBER() OVER (PARTITION BY zona ORDER BY monto DESC,id) AS posicion
FROM ventas ORDER BY zona,posicion;

WITH RECURSIVE niveles(n) AS (
  SELECT 1
  UNION ALL SELECT n+1 FROM niveles WHERE n<3
)
SELECT n FROM niveles ORDER BY n;
```

**Resultado esperado:** Ventas: 2/norte/50/1, 1/norte/20/2, 3/sur/12/1. Recursión: 1, 2 y 3.

## ¿Cuándo usarlo?

Usa CTE para aclarar pasos; ventana para conservar el detalle; recursión solo si un paso depende del anterior y puedes limitar los casos. En jerarquías reales debes prevenir ciclos.

## Practica y comprueba

Muestra únicamente la venta de mayor monto por zona.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en PostgreSQL pendiente.

[Referencia técnica](https://www.postgresql.org/docs/current/queries-with.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), capítulos 12–14.

[← Anterior](06-lee-y-resume-atributos-jsonb.md) · [Lo que sigue →](../PLAN-MAESTRO.md)
