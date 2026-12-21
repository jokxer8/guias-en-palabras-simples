# 10 · Ordena y detecta duplicados

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Con una lista de entregas resulta fácil contar dos veces el mismo envío.

### Antes de escribir

`WITH ... AS (...)` da nombre a una consulta temporal; no crea una tabla permanente. `ROW_NUMBER()` numera filas. `OVER (...)` indica cómo hacerlo: `PARTITION BY` reinicia la cuenta por envío y `ORDER BY id DESC` empieza por el ID más alto. `WHERE` filtra después de numerar; `=` compara y `>` selecciona valores mayores. La coma separa columnas y `*` selecciona todas.

![Agrupa por código → Numera cada grupo → Filtra por posición](../assets/10-recorrido.svg)

## ¿Por qué?

Separa el cálculo de la selección: así sabes qué registro descartas.

## ¿Para qué?

Conservar una fila por envío sin borrar datos.

## ¿Cómo?

1. En SQLite, crea la tabla en una base de práctica nueva. Ejecuta primero el bloque y luego cambia `n=1` por `n>1`.
2. Antes de ejecutar las consultas, anota qué resultado esperas y por qué.
3. Ejecuta el bloque en el orden indicado; compara con el resultado esperado.

```sql
CREATE TABLE envios(id INTEGER, codigo TEXT);
INSERT INTO envios VALUES (1,'A'),(2,'A'),(3,'B');
WITH orden AS (
  SELECT id, codigo, ROW_NUMBER() OVER (PARTITION BY codigo ORDER BY id DESC) AS n FROM envios
)
SELECT id,codigo FROM orden WHERE n=1 ORDER BY id;
```

Se conservan 2/A y 3/B. Al buscar descartes aparece 1/A.

## ¿Cuándo usarlo?

Cuando tengas un criterio claro para elegir la fila vigente; aquí el ID mayor representa el registro más nuevo.

## Practica y comprueba

Conserva el registro más antiguo por código. Antes de ejecutar predice ambos IDs.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Validación:** Ejemplo y práctica ejecutados con SQLite 3.55.0 en memoria. No se probaron otros motores.

[Documentación oficial](https://www.sqlite.org/windowfunctions.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 38,40,44–46.

[← Anterior](09-edita-y-revierte-en-una-transaccion.md) · [Siguiente →](11-consulta-vistas-e-inspecciona-planes.md)
