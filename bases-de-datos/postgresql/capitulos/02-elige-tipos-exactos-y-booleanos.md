# 02 · Elige tipos exactos y booleanos

[← Anterior](01-ubicate-en-una-sesion-de-psql.md) · [Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda sesión, base y rol efectivo. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. numeric(5,2) conserva dos decimales y boolean admite true, false o NULL; :: convierte a un tipo.

**Predice antes de ejecutar:** Qué condición es cierta para una estación sin estado? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Una tarifa se suma; un estado se confirma

Una estación puede estar abierta, cerrada o sin revisar. Además, cada ajuste de tarifa necesita conservar sus decimales. Verás cómo representar ambos datos y hacerles preguntas distintas.

## ¿Por qué?

Una tarifa y el estado de una estación representan cosas distintas. Guardarlos como textos dificulta calcular la tarifa o distinguir una estación cerrada de otra cuyo estado aún no se verificó.

## ¿Para qué?

Elegir un decimal exacto para importes y un booleano para estados, sin confundir NULL con false.

## ¿Cómo?

![Tarifa exacta → Estado de estación → Decisión explícita](../assets/02-recorrido.svg)

Abre una sesión en la base de práctica del capítulo anterior. Este ejemplo no crea ni modifica tablas.

En numeric(5,2), 5 es la cantidad total de dígitos y 2 son decimales: caben hasta tres dígitos antes del punto. numeric evita la aproximación binaria de real o double precision. NULL representa que no sabemos el estado. IS TRUE solo confirma valores true; IS NULL detecta el dato desconocido.

**Antes de ejecutar:** `WITH` da nombre a los datos durante la consulta y `VALUES` escribe las filas de prueba. `::` indica una conversión de tipo. Calcula el ajuste de Río y distingue «está abierta» de «todavía no sabemos».

```sql
WITH estaciones(nombre, tarifa, abierta) AS (
  VALUES ('Centro', 1.20::numeric(5,2), true),
         ('Parque', 0.80::numeric(5,2), false),
         ('Río',    1.00::numeric(5,2), NULL::boolean)
)
SELECT nombre, tarifa + 0.10::numeric AS tarifa_ajustada,
       abierta IS TRUE AS confirmada_abierta,
       abierta IS NULL AS pendiente
FROM estaciones
ORDER BY nombre COLLATE "C";
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Centro: 1.30, true, false. Parque: 0.90, false, false. Río: 1.10, false, true. psql puede mostrar t/f para booleanos.

</details>

## ¿Cuándo usarlo?

Usa numeric para importes que requieren precisión decimal. Usa boolean para un estado de sí/no; decide si tu regla admite además un estado desconocido.

## Ensayo guiado

Devuelve únicamente la estación confirmada como cerrada. Conserva nombre y tarifa original en la salida.

### Investiga y modifica

Cambia solo la tarifa de ajuste y comprueba que el estado no se altera. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: CTE estaciones con Centro/2.00/true, Parque/1.50/false y Río/1.80/NULL.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Calcula tarifa más 0.20 exactos. |
| Intermedia | Identifica las estaciones confirmadas abiertas y las pendientes por separado. |
| Difícil | Presenta los tres estados sin confundir falso con desconocido y explica qué evidencia falta para declarar Río cerrada. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Estaciones Luz/1.35/true, Río/2.15/false, Monte/3.00/NULL: suma 0.15 exactos.
- **7 días:** Separa confirmadas abiertas y estado desconocido; conserva tarifa.
- **30 días:** Una app llama cerradas a todas las que no son true. Demuestra que Monte no está confirmada cerrada, y prueba IS FALSE.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** contraste documental; ejecución pendiente en un servidor PostgreSQL.

[Tipos numéricos](https://www.postgresql.org/docs/18/datatype-numeric.html) · [Booleanos](https://www.postgresql.org/docs/18/datatype-boolean.html) · [Predicados de comparación](https://www.postgresql.org/docs/18/functions-comparison.html) · [Índice de referencia GoalKicker, capítulo 2](https://goalkicker.com/PostgreSQLBook/)

**Siguiente, después de practicar:** [Capítulo 03](03-tiempo-zonas-e-intervalos.md).
