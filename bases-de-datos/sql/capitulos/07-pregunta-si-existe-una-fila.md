# 07 · Pregunta si existe una fila relacionada

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Una respuesta por equipo

En el capítulo anterior un equipo podía salir varias veces al unirlo con sus solicitudes. Ahora solo quieres contestar sí o no por equipo: tiene alguna solicitud abierta?

## ¿Por qué?

Para listar equipos con una solicitud abierta no necesitas repetir un equipo por cada solicitud.

## ¿Para qué?

Una subconsulta es una consulta dentro de otra. `EXISTS` pregunta si devuelve al menos una fila. `NOT EXISTS` pregunta si no devuelve ninguna.

## ¿Cómo?

![Recorre un equipo → Busca coincidencias → Conserva sí o no](../assets/07-recorrido.svg)

Sigue en la misma sesión del capítulo 06, o vuelve a crear sus datos en una sesión nueva. La consulta interior usa `e.id` de la consulta exterior. `SELECT 1` basta: aquí importa que exista una fila, no el valor que seleccionas.

**Antes de ejecutar:** La consulta exterior recorre los equipos. Para cada uno, la consulta interior comprueba que el ID coincida y que el estado sea `abierta`. `EXISTS` se cumple con una coincidencia; `NOT EXISTS` se cumple con ninguna. Decide de qué lado queda Biblioteca: tiene una solicitud, pero está cerrada.

```sql
SELECT e.nombre FROM equipos AS e
WHERE EXISTS (
  SELECT 1 FROM solicitudes AS s
  WHERE s.equipo_id = e.id AND s.estado = 'abierta'
) ORDER BY e.id;

SELECT e.nombre FROM equipos AS e
WHERE NOT EXISTS (
  SELECT 1 FROM solicitudes AS s
  WHERE s.equipo_id = e.id AND s.estado = 'abierta'
) ORDER BY e.id;
```

**Resultado esperado:** La primera consulta devuelve Aula; la segunda devuelve Biblioteca y Lab. Biblioteca tiene una solicitud, pero no está abierta.

## ¿Cuándo usarlo?

Cuando la pregunta se responde con sí o no por fila. Si necesitas columnas de la otra tabla, vuelve a JOIN. No confundas «sin solicitudes abiertas» con «sin ninguna solicitud».

## Practica y comprueba

Busca solo los equipos que no tienen ninguna solicitud.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** Ejecutado en SQLite 3.55.0: tres comprobaciones de resultados (incluida la práctica).

[Referencia técnica](https://www.sqlite.org/lang_expr.html#the_exists_operator) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 17 y 52.

[← Anterior](06-relaciona-tablas-sin-perder-filas.md) · [Crea y puebla tablas de práctica →](08-crea-y-puebla-tablas-de-practica.md)
