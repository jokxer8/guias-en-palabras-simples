# 05 · Combinaciones, paginación y CTE

[← Capítulo 04](04-tablas-claves-restricciones-y-secuencias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Necesitas cliente SQL y una sesión autorizada de Oracle Database de prueba. Usa un esquema desechable y verifica conexión antes de escribir. Para DML desactiva autocommit; no experimentes en producción.

Sin consultar el capítulo anterior: Qué diferencia hay entre clave y descripción? Qué significa consultar dos conjuntos? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** WITH nombra conjuntos de consulta; INNER JOIN conserva coincidencias, LEFT JOIN conserva izquierda; ON declara condición; ORDER BY estabiliza orden, OFFSET omite filas y FETCH limita.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Una sala de estudio tiene una lista de actividades y otra de inscripciones. Queremos relacionarlas sin copiar el nombre de la actividad en cada inscripción. Luego mostraremos una página pequeña de resultados.

## ¿Por qué?

Los identificadores permiten relacionar datos guardados por separado. Una combinación sin condición correcta puede multiplicar filas y falsear un informe. Sin ordenar, tampoco sabemos qué aparece primero.

## ¿Para qué?

Construir resultados relacionados, identificar actividades sin inscripciones y limitar los registros que mostramos.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Dos conjuntos se relacionan por identificador y el resultado ordenado se divide en páginas.](../assets/05-recorrido.svg)

</details>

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

<details>
<summary>Abre después de registrar tu predicción</summary>

Espera dos filas: Lectura 51 y Lectura 52. Pintura no tiene coincidencias y por eso no aparece. La segunda clave de orden distingue las dos inscripciones de Lectura.

</details>

### Paso 2: conserva las actividades sin inscripción

<details>
<summary>Abre después de registrar tu predicción</summary>

Repite la sentencia entera cambiando JOIN por LEFT JOIN (no cambies ON). Espera tres filas: Lectura 51, Lectura 52 y Pintura NULL. La fila de Pintura no representa una inscripción; muestra que una actividad no tiene ninguna.

</details>

### Paso 3: selecciona una página

Repite la consulta LEFT JOIN con la sección final siguiente; las CTE se vuelven a declarar porque solo viven durante esa sentencia.

```sql
ORDER BY a.id ASC, i.id ASC
OFFSET 1 ROWS FETCH NEXT 1 ROWS ONLY;
```

La segunda fila es Lectura 52. Si cambias OFFSET a 2, será Pintura NULL. No hay cambios guardados. Si obtienes cuatro filas en el primer paso, revisa ON: dos actividades por dos inscripciones serían cuatro combinaciones sin una condición de relación. Si el editor no reconoce OFFSET, revisa tu versión y no sustituyas la consulta por comandos de escritura.

## ¿Cuándo usarlo?

Al generar informes, listados y pantallas paginadas. Usa LEFT JOIN para detectar entidades sin relación y un orden inequívoco para dividir resultados. En un sistema con datos que cambian entre páginas, paginar por posiciones puede omitir o repetir filas; aquí usamos datos fijos para aprender.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Construye CTE actividades 1/Arte,2/Lectura e inscripción 10/1; consulta coincidencias. | La consulta devuelve únicamente coincidencias de las dos CTE. |
| Intermedio | CTE actividades 1/Arte,2/Lectura,3/Teatro; inscripciones 10/1,11/1,12/3; compara inner y left. | Compara cardinalidad INNER y LEFT y distingue actividad sin inscripción. |
| Difícil | Agrega actividad 4 Música sin inscripción y pagina LEFT JOIN de dos filas con orden estable por ID actividad e inscripción; comprueba filas y ausencias. | Ordena con claves estables antes de paginar, valida ausencias y que se conservan filas de CTE. |

[Pistas progresivas](../practicas/05-pistas.md) · [Rectifica tus resultados](../practicas/05-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. WITH nombra conjuntos de consulta. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Agrega una tercera actividad, Debate, identificador 3, y una inscripción 53 para ella en las CTE. Mantén Pintura sin inscripción. Predice el número de filas en INNER JOIN y LEFT JOIN. Muestra la tercera fila de la consulta LEFT JOIN con paginación.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en Oracle Database pendiente. Los resultados son esperados.

[SELECT, combinaciones, WITH y limitación de filas](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/SELECT.html)

[← Capítulo 04](04-tablas-claves-restricciones-y-secuencias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Actividades 1 Arte,2 Lectura; inscripción 10/1: consulta coincidencias.
- **7 días:** Añade 3 Teatro y 11/1,12/3; compara INNER y LEFT.
- **30 días:** Añade 4 Música sin inscripción; pagina LEFT JOIN por actividad ID e inscripción ID para evitar empate inestable.

Cuando completes los capítulos 05–08, usa también la [evaluación acumulativa del módulo 2](../evaluaciones/EVALUACIONES.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 06](06-funciones-estadisticas-y-ventanas.md).
