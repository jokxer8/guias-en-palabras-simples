# 05 · Combinaciones, paginación y CTE

[← Capítulo 04](04-tablas-claves-restricciones-y-secuencias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 06 · Funciones, estadísticas y ventanas

## Empieza por la idea

Una sala de estudio tiene una lista de actividades y otra de inscripciones. Queremos relacionarlas sin copiar el nombre de la actividad en cada inscripción. Luego mostraremos una página pequeña de resultados.

## ¿Por qué?

Los identificadores permiten relacionar datos guardados por separado. Una combinación sin condición correcta puede multiplicar filas y falsear un informe. Sin ordenar, tampoco sabemos qué aparece primero.

## ¿Para qué?

Construir resultados relacionados, identificar actividades sin inscripciones y limitar los registros que mostramos.

## ¿Cómo?

![Dos conjuntos se relacionan por identificador y el resultado ordenado se divide en páginas.](../assets/05-recorrido.svg)

### Las piezas nuevas

- Una CTE (expresión de tabla común) es un resultado temporal con nombre, disponible dentro de una única consulta. `WITH actividades AS (...)` da un nombre al conjunto entre paréntesis; la coma después del cierre permite definir otra CTE. No crea una tabla permanente.
- `UNION ALL` apila filas de consultas con el mismo número de columnas compatibles, conservando incluso duplicados. DUAL proporciona una fila por cada SELECT como vimos antes.
- `SELECT 1 AS id, 'Lectura' AS nombre FROM dual` asigna nombres a columnas de resultado mediante AS. Las comas separan columnas. Las siguientes filas de UNION ALL usan los nombres de la primera consulta.
- `JOIN inscripciones i ON a.id = i.actividad_id` combina filas con igualdad de identificador. `a` e `i` son alias cortos para las fuentes; el punto distingue la columna de su fuente. Oracle usa el alias de tabla sin AS. JOIN sin otra palabra equivale a INNER JOIN (solo coincidencias).
- `LEFT JOIN` conserva todas las filas de la fuente izquierda aunque no haya coincidencia a la derecha; esas columnas de la derecha mostrarán NULL.
- `ORDER BY` ordena el resultado; `ASC` indica ascendente. `OFFSET 1 ROWS` omite una fila y `FETCH NEXT 1 ROWS ONLY` toma como máximo una después. Es importante ordenar por una clave que distinga cada fila para que la página sea reproducible. Estas cláusulas están disponibles desde Oracle 12c.

### Paso 1: combina datos ficticios sin crear tablas

Antes de ejecutar, predice qué ocurrirá con Pintura. En tu editor SQL autorizado (o FreeSQL), ejecuta la sentencia completa desde WITH al punto y coma:

```sql
WITH actividades AS (
    SELECT 1 AS id, 'Lectura' AS nombre FROM dual
    UNION ALL
    SELECT 2, 'Pintura' FROM dual
),
inscripciones AS (
    SELECT 51 AS id, 1 AS actividad_id FROM dual
    UNION ALL
    SELECT 52, 1 FROM dual
)
SELECT a.nombre, i.id AS inscripcion
FROM actividades a
JOIN inscripciones i ON a.id = i.actividad_id
ORDER BY a.id ASC, i.id ASC;
```

Espera dos filas: Lectura 51 y Lectura 52. Pintura no tiene coincidencias y por eso no aparece. La segunda clave de orden distingue las dos inscripciones de Lectura.

### Paso 2: conserva las actividades sin inscripción

Repite la sentencia entera cambiando JOIN por LEFT JOIN (no cambies ON). Espera tres filas: Lectura 51, Lectura 52 y Pintura NULL. La fila de Pintura no representa una inscripción; muestra que una actividad no tiene ninguna.

### Paso 3: selecciona una página

Repite la consulta LEFT JOIN con la sección final siguiente; las CTE se vuelven a declarar porque solo viven durante esa sentencia.

```sql
ORDER BY a.id ASC, i.id ASC
OFFSET 1 ROWS FETCH NEXT 1 ROWS ONLY;
```

La segunda fila es Lectura 52. Si cambias OFFSET a 2, será Pintura NULL. No hay cambios guardados. Si obtienes cuatro filas en el primer paso, revisa ON: dos actividades por dos inscripciones serían cuatro combinaciones sin una condición de relación. Si el editor no reconoce OFFSET, revisa tu versión y no sustituyas la consulta por comandos de escritura.

## ¿Cuándo usarlo?

Al generar informes, listados y pantallas paginadas. Usa LEFT JOIN para detectar entidades sin relación y un orden inequívoco para dividir resultados. En un sistema con datos que cambian entre páginas, paginar por posiciones puede omitir o repetir filas; aquí usamos datos fijos para aprender.

### Practica y comprueba

Agrega una tercera actividad, Debate, identificador 3, y una inscripción 53 para ella en las CTE. Mantén Pintura sin inscripción. Predice el número de filas en INNER JOIN y LEFT JOIN. Muestra la tercera fila de la consulta LEFT JOIN con paginación.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en Oracle Database pendiente. Los resultados son esperados.

[SELECT, combinaciones, WITH y limitación de filas](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/SELECT.html)

[← Capítulo 04](04-tablas-claves-restricciones-y-secuencias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 06 · Funciones, estadísticas y ventanas
