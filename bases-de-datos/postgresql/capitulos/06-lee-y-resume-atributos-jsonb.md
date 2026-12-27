# 06 · Lee y resume atributos con JSONB

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda datos ausentes y agregación de filas. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. -> extrae JSON; ->> devuelve texto; claves ausentes pueden producir NULL SQL; GROUP BY reúne filas por valor.

**Predice antes de ejecutar:** Un objeto sin equipo produce una fila o desaparece? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Consultar una ficha que trae campos opcionales

Dos eventos tienen zona, pero solo uno trae el tipo de equipo. No necesitas convertir toda la ficha en columnas antes de leer ese atributo.

## ¿Por qué?

Dos sensores pueden compartir una estructura general y tener detalles distintos. No todos traen el campo zona.

## ¿Para qué?

`jsonb` guarda datos JSON procesables. `->` conserva un valor JSON; `->>` extrae texto para mostrarlo o agruparlo.

## ¿Cómo?

![Documento JSONB → Extrae un campo → Agrupa por zona](../assets/06-recorrido.svg)

En `psql`, usa una base de práctica. Las comillas simples delimitan el literal SQL; las comillas dobles son parte de JSON. Pon los datos fijos de uso común en columnas: JSONB no sustituye todas las tablas.

**Antes de ejecutar:** `jsonb` guarda el documento como un valor consultable. `->` entra en un campo y mantiene el resultado como JSON; `->>` lo lee como texto. En el resumen, `COALESCE` da una etiqueta al evento sin zona. Predice cuál evento tiene tipo y cuál aparece en el grupo «sin zona».

```sql
CREATE TEMP TABLE eventos06(id integer PRIMARY KEY, detalle jsonb);
INSERT INTO eventos06 VALUES
 (1,'{"zona":"norte","equipo":{"tipo":"sensor"}}'),
 (2,'{"zona":"norte"}'),(3,'{}');

SELECT id, detalle->'equipo'->>'tipo' AS tipo FROM eventos06 ORDER BY id;
SELECT COALESCE(detalle->>'zona','sin zona') AS zona, COUNT(*) AS total
FROM eventos06 GROUP BY 1 ORDER BY 1;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Primera salida: 1/sensor, 2/NULL, 3/NULL. Resumen: norte/2, sin zona/1. En psql, NULL puede aparecer vacío; `\pset null '(NULL)'` lo hace visible.

</details>

## ¿Cuándo usarlo?

Para atributos variables que aún necesitas consultar. Si el atributo será obligatorio y debe tener reglas fuertes, considera una columna. Aquí «sin zona» es una etiqueta de salida.

## Ensayo guiado

Cuenta eventos con el tipo «sensor».

### Investiga y modifica

Cambia solo la zona de un documento y repite el conteo. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Eventos del ejemplo más (4,{"zona":"sur","equipo":{"tipo":"sensor"}}).

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista ID y tipo de equipo. |
| Intermedia | Agrupa por zona, mostrando ausencia como sin zona. |
| Difícil | Cuenta sensores y contrasta con el total de eventos; explica por qué faltar tipo no equivale a un equipo distinto confirmado. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisado con la referencia técnica. Ejecución de este ejemplo en PostgreSQL pendiente.

[Referencia técnica](https://www.postgresql.org/docs/current/functions-json.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), capítulos 10–11.

[← Anterior](05-altas-y-cambios-con-returning.md) · [Siguiente →](07-organiza-consultas-con-cte-y-ventanas.md)
