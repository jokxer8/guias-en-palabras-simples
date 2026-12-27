# 15 · Práctica avanzada: auditoría reproducible de préstamos

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Ahora un informe no basta: alguien debe poder comprobar qué préstamos se repiten, qué lector no existe y si una corrección propuesta deja intacto el conjunto original. Prepararemos una auditoría reproducible sobre registros ficticios e imperfectos, sin borrar datos y sin modificar un sistema real.

### Antes de escribir

`CREATE VIEW` guarda una consulta con nombre, no una copia independiente de las filas. `GROUP BY codigo` agrupa códigos que se repiten y `HAVING COUNT(*) > 1` conserva solo grupos con más de una fila. `NOT EXISTS` niega la existencia de una fila; `SELECT 1` dentro de esa condición sirve para preguntar si existe una coincidencia, no para traer sus datos. `IS NULL` reconoce ausencia si la columna admite nulos. `BEGIN` inicia una transacción, `UPDATE ... SET ... WHERE` modifica únicamente las filas que cumplen el filtro, y `ROLLBACK` revierte lo ensayado (capítulo 09). `AS` nombra, el punto indica tabla/columna, `=` compara en WHERE/ON y asigna dentro de SET; `>` compara cantidades. Comas, comillas, asterisco, paréntesis y punto y coma conservan el significado de los capítulos anteriores. `fila` identifica la fila de prueba; `codigo` identifica el préstamo según el negocio y aquí se permite repetirlo deliberadamente.

![Detecta anomalías → Ensaya sin borrar → Revierte y verifica](../assets/15-recorrido.svg)

## Recupera y prepara

Recuerda cómo combinar agrupación, NOT EXISTS, transacción y vista. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. Un duplicado de código no es necesariamente copia idéntica; un huérfano carece de relación; el rollback recupera el estado previo.

**Predice antes de ejecutar:** Qué hallazgo no justifica borrar una fila por sí mismo? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## ¿Por qué?

Una conclusión sin datos originales ni regla de auditoría no puede repetirse. Evitar borrar candidatos permite investigar causas antes de adoptar una corrección.

## ¿Para qué?

Comprobar duplicados, relaciones incompletas y una corrección reversible. Guardar reglas, salidas y limitaciones como evidencia.

## ¿Cómo?

Abre una base SQLite desechable nueva. En el bloque de preparación hay cuatro filas; identifica cuáles tienen el mismo código y cuál apunta a un lector inexistente. Luego ejecuta cada consulta y guarda su salida antes de ensayar el cambio.

```sql
CREATE TABLE lectores(id INTEGER PRIMARY KEY, nombre TEXT);
CREATE TABLE eventos(fila INTEGER PRIMARY KEY, codigo INTEGER, lector_id INTEGER, estado TEXT);
INSERT INTO lectores VALUES (1,'Ana'),(2,'Luis');
INSERT INTO eventos VALUES (1,100,1,'abierto'),(2,100,1,'abierto'),(3,101,9,'abierto'),(4,102,2,'cerrado');
CREATE VIEW duplicados AS SELECT codigo,COUNT(*) AS cantidad
FROM eventos GROUP BY codigo HAVING COUNT(*)>1;
SELECT codigo,cantidad FROM duplicados ORDER BY codigo;
SELECT e.fila FROM eventos AS e
WHERE NOT EXISTS (SELECT 1 FROM lectores AS l WHERE l.id=e.lector_id)
ORDER BY e.fila;
SELECT COUNT(*) FROM eventos;
BEGIN;
UPDATE eventos SET lector_id=2 WHERE fila=3;
SELECT lector_id FROM eventos WHERE fila=3;
ROLLBACK;
SELECT lector_id FROM eventos WHERE fila=3;
```

Duplicados: 100/2. Relación incompleta: fila 3. Total original: 4. El ensayo muestra 2 para la fila 3; tras ROLLBACK vuelve a mostrar 9. Ese cambio solo prueba el mecanismo, no que Luis sea el lector correcto. Si no vuelve a 9, no continúes: estás en otra transacción o has confirmado el cambio.

## ¿Cuándo usarlo?

Antes de consolidar datos importados, documentar un defecto de calidad o proponer una reparación autorizada. SQLite no sustituye las comprobaciones de permisos o motores distintos.

## Ensayo guiado

En una copia desechable nueva del caso anterior añade (5,103,2,'abierto'), (6,103,2,'cerrado') y (7,104,8,'abierto'). Diseña una auditoría que enumere códigos repetidos, relaciones huérfanas y estados ordenados; compara el total de filas con los grupos de estado. Ensaya cambiar la fila 7 a lector 1 y demuestra que después de revertir conserva 8. No borres duplicados automáticamente: describe qué evidencia necesitarías para resolver cada par. Guarda datos de entrada, consultas, resultados iniciales y finales y versión del motor.

### Investiga y modifica

Cambia un lector huérfano dentro de transacción, revierte y vuelve a comprobar la relación. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Usa lectores 1,2 y eventos originales más (5,102,2,'abierto'),(6,103,8,'cerrado').

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Enumera códigos repetidos y cantidad de apariciones. |
| Intermedia | Identifica huérfanos y cruza conteos por estado con número total de eventos. |
| Difícil | Simula corregir el lector de la fila 6 a ID1 (un cambio ficticio únicamente para practicar), revierte y entrega bitácora con consultas, evidencia inicial y final; no borres ningún duplicado. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Eventos 1/A/1/abierto,2/A/1/cerrado,3/B/9/abierto; lectores 1,2: cuenta duplicados.
- **7 días:** Detecta huérfano y comprueba suma por estado igual al número de eventos.
- **30 días:** Ensaya corregir lector 9 por 2 en evento 3, compara huérfanos y revierte. No borres duplicados.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejecutado en SQLite 3.55.0 en memoria: 11 resultados de ejemplo y práctica comprobados. No se probaron otros motores.

[Documentación oficial](https://www.sqlite.org/lang_select.html) · [Referencia complementaria](https://www.sqlite.org/lang_transaction.html) · [Referencia complementaria](https://www.sqlite.org/lang_createview.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/).

[← Anterior](14-practica-intermedia-informes-multi-tabla.md) · [Finaliza el recorrido y vuelve al índice →](README.md)

## Comprueba el módulo 3 antes de seguir

Ya exploraste ROW_NUMBER y duplicados; Vista, índice y plan; Parámetros y acceso; Informe, estado y conciliación; Relaciones y agregado con ceros; Auditoría, huérfanos y reversión. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 10–15](../EVALUACIONES-POR-MODULOS.md#módulo-3) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](10-ordena-y-detecta-duplicados.md) · [Continuidad del Plan Maestro](../PLAN-MAESTRO.md)
