# 04 · Crea una tabla y reconoce datos ausentes

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Texto vacío y dato ausente no son la misma fila

Una solicitud trae «Ana» con espacios, otra trae solo espacios y otra no trae nombre. El informe puede mostrar la misma etiqueta en las dos últimas sin ocultar la diferencia del dato original.

## ¿Por qué?

Una mesa de ayuda tiene nombres con espacios de más y otros ausentes. No significan lo mismo.

## ¿Para qué?

Dar identidad a cada solicitud y mostrar una lista legible sin reescribir los datos.

## ¿Cómo?

![Recorta espacios → Detecta texto vacío → Muestra un valor alterno](../assets/04-recorrido.svg)

Crea una tabla temporal con una clave primaria. btrim recorta espacios, NULLIF cambia una cadena vacía a NULL, y COALESCE aporta un valor para mostrar. IS NULL comprueba un nulo.

**Entorno:** PostgreSQL, con psql o un editor de consultas, en una sesión de práctica. 

**Antes de ejecutar:** `CREATE TEMP TABLE` prepara datos para la sesión y `PRIMARY KEY` identifica cada ficha. En la salida, `btrim` recorta extremos; `NULLIF` convierte la cadena vacía en `NULL`; `COALESCE` muestra un texto alterno. `IS NULL` mira el nombre original. Sigue las filas 2 y 3 a mano y decide cuál dirá que el original ya era nulo.

```sql
CREATE TEMP TABLE solicitudes_practica (
    id integer PRIMARY KEY,
    nombre text
);
INSERT INTO solicitudes_practica VALUES
    (1, '  Ana  '), (2, '   '), (3, NULL);
SELECT id,
       COALESCE(NULLIF(btrim(nombre), ''), '(sin nombre)') AS para_mostrar,
       nombre IS NULL AS era_nulo
FROM solicitudes_practica
ORDER BY id;
```

**Resultado esperado:** (1, Ana, false), (2, sin nombre, false), (3, sin nombre, true). psql suele mostrar los booleanos como f y t. La tabla temporal se va al cerrar la sesión.

## ¿Cuándo usarlo?

Cuando ensayas una estructura o revisas texto importado de un formulario.

## Practica y comprueba

Lista solo los ID cuyo texto no tiene información después del recorte.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** Revisión documental; no ejecutado en PostgreSQL.

[Referencia técnica](https://www.postgresql.org/docs/current/functions-string.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), capítulos 4–7.

[← Anterior](03-tiempo-zonas-e-intervalos.md) · [Siguiente →](05-altas-y-cambios-con-returning.md)
