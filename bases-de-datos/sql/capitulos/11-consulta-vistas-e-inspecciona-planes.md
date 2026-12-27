# 11 · Consulta vistas e inspecciona planes

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Un tablero de talleres repite la misma consulta por sala. Puedes darle nombre y observar cómo el motor encuentra sus filas.

### Antes de escribir

`CREATE VIEW ... AS` guarda una consulta, no una copia de sus filas. `CREATE INDEX nombre ON tabla(columna)` crea una estructura de búsqueda. En SQLite, `EXPLAIN QUERY PLAN` muestra la estrategia, no cuánto tardó: `SCAN` recorre y `SEARCH` busca por una condición. Los paréntesis envuelven la columna del índice, y `=` compara el texto entre comillas simples.

![Lee la vista → Inspecciona el plan → Compara con índice](../assets/11-recorrido.svg)

## Recupera y prepara

Recuerda selección y filtros. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. Una VIEW guarda una consulta; EXPLAIN QUERY PLAN describe estrategia; INDEX ofrece una estructura auxiliar sin alterar registros.

**Predice antes de ejecutar:** El índice determina el resultado o la forma de buscar? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## ¿Por qué?

Evita copiar la misma consulta y permite inspeccionar el trabajo del motor.

## ¿Para qué?

Reutilizar la selección de talleres y estudiar la búsqueda por sala.

## ¿Cómo?

1. Usa otra base SQLite de práctica. Lee el plan antes del índice y vuelve a consultarlo después, sin cambiar el filtro.
2. Antes de ejecutar las consultas, anota qué resultado esperas y por qué.
3. Ejecuta el bloque en el orden indicado; compara con el resultado esperado.

```sql
CREATE TABLE talleres(id INTEGER, sala TEXT);
INSERT INTO talleres VALUES (1,'Sur'),(2,'Norte'),(3,'Sur');
CREATE VIEW agenda AS SELECT id,sala FROM talleres;
SELECT id FROM agenda WHERE sala='Norte';
EXPLAIN QUERY PLAN SELECT id FROM agenda WHERE sala='Norte';
CREATE INDEX ix_sala ON talleres(sala);
EXPLAIN QUERY PLAN SELECT id FROM agenda WHERE sala='Norte';
```

La consulta trae 2. En SQLite de práctica, el plan normalmente cambia de `SCAN` a `SEARCH` usando `ix_sala`; el formato no es portable.

## ¿Cuándo usarlo?

Cuando una consulta se repite o debes justificar un índice; en tablas pequeñas el motor puede preferir un recorrido.

## Ensayo guiado

Consulta la sala Sur y predice sus dos IDs. Comprueba que el índice no cambia las filas.

### Investiga y modifica

Compara EXPLAIN antes y después sin asegurar que elegirá siempre el índice. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Usa talleres y agrega (4,'Este'),(5,'Sur') antes de crear agenda.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista IDs de Este mediante la vista. |
| Intermedia | Compara dos consultas, vista frente a tabla filtradas por Sur, y verifica igualdad de filas. |
| Difícil | Registra planes con y sin índice en copias separadas; explica rendimiento frente a corrección sin prometer que mejoró el tiempo. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Talleres 1/Sur,2/Este,3/Sur,4/Norte: consulta Este desde la vista.
- **7 días:** Compara tabla y vista para Sur; verifica el mismo conjunto de IDs.
- **30 días:** Con y sin índice de región, compara resultado Norte y plan. Si aparece SCAN o SEARCH, explica que plan no mide duración real.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejemplo y práctica ejecutados con SQLite 3.55.0 en memoria. No se probaron otros motores.

[Documentación oficial](https://www.sqlite.org/eqp.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 16,37,47–48.

[← Anterior](10-ordena-y-detecta-duplicados.md)

**Siguiente, después de practicar:** [Capítulo 12](12-consulta-con-parametros-y-permisos-minimos.md).
