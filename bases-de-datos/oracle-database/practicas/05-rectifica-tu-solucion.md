# 05 · Rectifica tu solución

[← Capítulo 05](../capitulos/05-combinaciones-paginacion-y-cte.md) · [Capítulos](../capitulos/README.md)

Consulta de referencia, sin crear objetos:

```sql
WITH actividades AS (
    SELECT 1 AS id, 'Lectura' AS nombre FROM dual
    UNION ALL SELECT 2, 'Pintura' FROM dual
    UNION ALL SELECT 3, 'Debate' FROM dual
), inscripciones AS (
    SELECT 51 AS id, 1 AS actividad_id FROM dual
    UNION ALL SELECT 52, 1 FROM dual
    UNION ALL SELECT 53, 3 FROM dual
)
SELECT a.nombre, i.id AS inscripcion
FROM actividades a LEFT JOIN inscripciones i ON a.id = i.actividad_id
ORDER BY a.id ASC, i.id ASC
OFFSET 2 ROWS FETCH NEXT 1 ROWS ONLY;
```

Espera Pintura y NULL. Sin paginación, LEFT JOIN devuelve cuatro filas y JOIN devuelve tres. Elimina únicamente las cláusulas OFFSET y FETCH de la consulta para comprobarlo.

**Resultados esperados; ejecución pendiente.**


## Rectificación de los tres retos 3.0

INNER devuelve 1 en primer caso. Segundo INNER 3, LEFT 4 (una sin inscripción). Añadir otra sin inscripción da LEFT 5. OFFSET/FETCH actúan después de orden, no eliminan datos.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/05-combinaciones-paginacion-y-cte.md)
