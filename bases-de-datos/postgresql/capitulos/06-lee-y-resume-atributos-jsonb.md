# 06 · Lee y resume atributos con JSONB

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Consultar una ficha que trae campos opcionales

Dos eventos tienen zona, pero solo uno trae el tipo de equipo. No necesitas convertir toda la ficha en columnas antes de leer ese atributo.

## ¿Por qué?

Dos sensores pueden compartir una estructura general y tener detalles distintos. No todos traen el campo zona.

## ¿Para qué?

`jsonb` guarda datos JSON procesables. `->` conserva un valor JSON; `->>` extrae texto para mostrarlo o agruparlo.

## ¿Cómo?

![Documento JSONB → Extrae un campo → Agrupa por zona](../assets/06-recorrido.svg)

En `psql`, usa una base de práctica. Las comillas simples delimitan el literal SQL; las comillas dobles son parte de JSON. Pon los datos fijos de uso común en columnas: JSONB no sustituye todas las tablas.

**Antes de ejecutar:** `jsonb` guarda el documento como un valor consultable. `->` entra en un campo y mantiene el resultado como JSON; `->>` lo lee como texto. En el resumen, `COALESCE` da una etiqueta al evento sin zona. Predice cuál evento tiene tipo, y cuál aparece en el grupo «sin zona».

```sql
CREATE TEMP TABLE eventos06(id integer PRIMARY KEY, detalle jsonb);
INSERT INTO eventos06 VALUES
 (1,'{"zona":"norte","equipo":{"tipo":"sensor"}}'),
 (2,'{"zona":"norte"}'),(3,'{}');

SELECT id, detalle->'equipo'->>'tipo' AS tipo FROM eventos06 ORDER BY id;
SELECT COALESCE(detalle->>'zona','sin zona') AS zona, COUNT(*) AS total
FROM eventos06 GROUP BY 1 ORDER BY 1;
```

**Resultado esperado:** Primera salida: 1/sensor, 2/NULL, 3/NULL. Resumen: norte/2, sin zona/1. En psql, NULL puede aparecer vacío; `\pset null '(NULL)'` lo hace visible.

## ¿Cuándo usarlo?

Para atributos variables que aún necesitas consultar. Si el atributo será obligatorio y debe tener reglas fuertes, considera una columna. Aquí «sin zona» es una etiqueta de salida.

## Practica y comprueba

Cuenta eventos con el tipo «sensor».

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en PostgreSQL pendiente.

[Referencia técnica](https://www.postgresql.org/docs/current/functions-json.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), capítulos 10–11.

[← Anterior](05-altas-y-cambios-con-returning.md) · [Siguiente →](07-organiza-consultas-con-cte-y-ventanas.md)
