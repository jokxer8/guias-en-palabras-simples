# 04 · Agrupa filas y filtra grupos

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda WHERE y el orden de las filas. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. COUNT(*) cuenta filas; COUNT(columna) omite NULL; HAVING decide qué grupos sobreviven después de agrupar.

**Predice antes de ejecutar:** El registro pendiente de 99 minutos cuenta para el resumen de realizadas? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Una fila por sala, no por revisión

En el capítulo anterior filtraste filas individuales. Aquí vas a reunir las revisiones hechas de cada sala y distinguir cuántas fichas existen de cuántas tienen minutos anotados.

## ¿Por qué?

Cada fila es una revisión, no un resumen de la sala.

## ¿Para qué?

Mostrar una fila por sala y distinguir registros de minutos medidos.

## ¿Cómo?

![Filtra revisiones → Agrupa por sala → Aplica el mínimo](../assets/04-recorrido.svg)

**Entorno:** SQLite 3.55.0 (los ejemplos son de SQL general; no se afirma que otros motores tengan el mismo soporte). 

**Antes de ejecutar:** Sigue el cálculo de Norte: `WHERE` admite dos fichas hechas, `GROUP BY` las junta, `COUNT(*)` cuenta las dos y `COUNT(minutos)` solo la que tiene un número. `SUM` suma los minutos conocidos y `AVG` calcula su promedio. `HAVING` aplica el mínimo al grupo ya formado. Predice si Norte debe aparecer aunque solo tenga una medición.

```sql
CREATE TEMPORARY TABLE revisiones (sala VARCHAR(20), minutos INTEGER, estado VARCHAR(12));
INSERT INTO revisiones VALUES ('Este',12,'hecha'),('Este',18,'hecha'),
  ('Este',99,'pendiente'),('Norte',10,'hecha'),('Norte',NULL,'hecha'),('Sur',25,'hecha');

SELECT sala, COUNT(*) AS registros, COUNT(minutos) AS medidos,
       SUM(minutos) AS total, AVG(minutos) AS promedio
FROM revisiones
WHERE estado = 'hecha'
GROUP BY sala
HAVING COUNT(*) >= 2
ORDER BY sala;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Este: 2 registros, 2 mediciones, total 30, promedio 15. Norte: 2 registros, 1 medición, total 10, promedio 10. El promedio ignora el NULL y no lo convierte en cero. No selecciones columnas que no estén agrupadas ni agregadas.

</details>

## ¿Cuándo usarlo?

En informes por categoría, sede o turno. No agrupes si necesitas una fila por registro.

## Ensayo guiado

Conserva solo las salas con dos mediciones numéricas y no cambies el filtro de estado.

### Investiga y modifica

Cambia solo HAVING para pedir dos mediciones numéricas y observa la sala que desaparece. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Añade ('Sur',15,'hecha') y ('Sur',NULL,'hecha') a revisiones del ejemplo.

**Datos preparados para los retos (no son una solución):** abre una sesión SQLite nueva en memoria como en [Preparación desde cero](../PREPARA-TU-ENTORNO.md), donde se explican CREATE, tipos, INSERT y sus signos. Copia solo este bloque una vez. Crear e insertar por cuenta propia se aprende en el capítulo 08; aquí debes comprender los datos y escribir las consultas, no memorizar la preparación. En papel, utiliza esas mismas filas sin ejecutar nada.

<!-- datos-contraprueba:sql-04 -->
~~~sql
CREATE TEMP TABLE revisiones(sala TEXT,minutos INTEGER,estado TEXT);
INSERT INTO revisiones VALUES ('Este',12,'hecha'),('Este',18,'hecha'),('Este',99,'pendiente'),('Norte',10,'hecha'),('Norte',NULL,'hecha'),('Sur',25,'hecha'),('Sur',15,'hecha'),('Sur',NULL,'hecha');
~~~

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Cuenta filas realizadas por sala, incluyendo las sin duración. |
| Intermedia | Calcula total y conteo de minutos medidos, conservando solo salas con dos o más mediciones. |
| Difícil | Explica por qué una sala con tres registros no tiene necesariamente tres minutos medidos; contrasta COUNT(*) con COUNT(minutos). |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Revisiones Norte/0/hecha, Norte/NULL/hecha, Sur/7/hecha: cuenta filas realizadas por sala.
- **7 días:** Resume mediciones y suma para ambas salas; conserva grupos con al menos una medición.
- **30 días:** Conserva Norte aunque duración sea cero; añade Sur/NULL/hecha y explica qué cambia en COUNT(*) y qué permanece en COUNT(minutos).

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** SQLite: dos comprobaciones (ejemplo y práctica).

[Referencia técnica](https://www.sqlite.org/lang_select.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 7, 13, 39–43.

[← Anterior](03-ordena-y-filtra-resultados.md)

## Comprueba el módulo 1 antes de seguir

Ya exploraste Proyección y orden; NULL, texto y cero; Filtro, intervalo y desempate; Agregación, NULL y HAVING. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 01–04](../EVALUACIONES-POR-MODULOS.md#módulo-1) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](01-elige-columnas-de-una-tabla.md) · [Continuar después: capítulo 05](05-combina-conjuntos.md)
