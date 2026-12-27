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

## Diagnóstico de la regla y repetición breve

INNER solo coincidencias; LEFT conserva actividades sin filas. ORDER BY claves antes de OFFSET FETCH; NULL de lado derecho representa ausencia.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~sql
WITH actividades AS (SELECT 1 id,'Arte' titulo FROM DUAL UNION ALL SELECT 2,'Lectura' FROM DUAL), inscripciones AS (SELECT 10 id,1 actividad_id FROM DUAL)
SELECT a.id,a.titulo,i.id AS inscripcion FROM actividades a INNER JOIN inscripciones i ON a.id=i.actividad_id;
WITH actividades AS (SELECT 1 id,'Arte' titulo FROM DUAL UNION ALL SELECT 2,'Lectura' FROM DUAL UNION ALL SELECT 3,'Teatro' FROM DUAL), inscripciones AS (SELECT 10 id,1 actividad_id FROM DUAL UNION ALL SELECT 11,1 FROM DUAL UNION ALL SELECT 12,3 FROM DUAL)
SELECT a.id,a.titulo,i.id AS inscripcion FROM actividades a LEFT JOIN inscripciones i ON a.id=i.actividad_id ORDER BY a.id,i.id;
WITH actividades AS (SELECT 1 id,'Arte' titulo FROM DUAL UNION ALL SELECT 2,'Lectura' FROM DUAL UNION ALL SELECT 3,'Teatro' FROM DUAL UNION ALL SELECT 4,'Música' FROM DUAL), inscripciones AS (SELECT 10 id,1 actividad_id FROM DUAL UNION ALL SELECT 11,1 FROM DUAL UNION ALL SELECT 12,3 FROM DUAL)
SELECT a.id,a.titulo,i.id AS inscripcion FROM actividades a LEFT JOIN inscripciones i ON a.id=i.actividad_id ORDER BY a.id,i.id OFFSET 0 ROWS FETCH NEXT 2 ROWS ONLY;
~~~

Fácil 1 coincidencia Arte/10. Media LEFT: Arte10,Arte11,LecturaNULL,Teatro12; sustituye LEFT por INNER para contrastar tres coincidencias. Difícil: repite consulta final con OFFSET 2 y 4: primera página Arte10/11; segunda Lectura NULL/Teatro12; tercera Música NULL. Sin ID de inscripción, las dos de Arte no tienen desempate reproducible. No se altera CTE.
