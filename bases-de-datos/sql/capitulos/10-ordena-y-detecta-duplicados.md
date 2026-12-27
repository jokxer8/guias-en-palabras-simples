# 10 · Ordena y detecta duplicados

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Con una lista de entregas resulta fácil contar dos veces el mismo envío.

### Antes de escribir

`WITH ... AS (...)` da nombre a una consulta temporal; no crea una tabla permanente. `ROW_NUMBER()` numera filas. `OVER (...)` indica cómo hacerlo: `PARTITION BY` reinicia la cuenta por envío y `ORDER BY id DESC` empieza por el ID más alto. `WHERE` filtra después de numerar; `=` compara y `>` selecciona valores mayores. La coma separa columnas y `*` selecciona todas.

![Agrupa por código → Numera cada grupo → Filtra por posición](../assets/10-recorrido.svg)

## Recupera y prepara

Recuerda GROUP BY y el criterio estable de orden. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. ROW_NUMBER numera filas en cada PARTITION BY; WITH nombra una consulta auxiliar para filtrar su resultado.

**Predice antes de ejecutar:** En dos envíos del mismo código cuál recibe el número 1 si ordenas por id descendente? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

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

## Ensayo guiado

Conserva el registro más antiguo por código. Antes de ejecutar predice ambos IDs.

### Investiga y modifica

Invierte solo el orden dentro de OVER y explica el ID que cambia. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Añade a envios (4,'B'),(5,'C'),(6,'A').

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Selecciona el ID mayor de cada código. |
| Intermedia | Elabora una segunda salida con el ID menor y compara. |
| Difícil | Una auditoría necesita identificar los duplicados sin borrarlos: conserva todas las filas numeradas e identifica las que quedarían fuera si conservases la última. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Envíos 7/A,2/A,5/B,8/B,9/C: conserva el más reciente por ID.
- **7 días:** Numera por código e ID ascendente; presenta el primero de cada grupo.
- **30 días:** Un reporte elimina duplicados sin auditoría: genera vista de todas las filas con posición, marca las excluidas y cuenta las cinco originales.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejemplo y práctica ejecutados con SQLite 3.55.0 en memoria. No se probaron otros motores.

[Documentación oficial](https://www.sqlite.org/windowfunctions.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 38,40,44–46.

[← Anterior](09-edita-y-revierte-en-una-transaccion.md)

**Siguiente, después de practicar:** [Capítulo 11](11-consulta-vistas-e-inspecciona-planes.md).
