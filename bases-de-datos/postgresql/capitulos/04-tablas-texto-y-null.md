# 04 · Crea una tabla y reconoce datos ausentes

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda NULL, tipo text y comparación. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. btrim recorta espacios; NULLIF convierte igualdad con cadena vacía en NULL; COALESCE toma alternativa; IS NULL detecta valor original ausente.

**Predice antes de ejecutar:** Qué queda al recortar una cadena compuesta solo de espacios? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Texto vacío y dato ausente no son la misma fila

Una solicitud trae «Ana» con espacios, otra trae solo espacios y otra no trae nombre. El informe puede mostrar la misma etiqueta en las dos últimas sin ocultar la diferencia del dato original.

## ¿Por qué?

Una mesa de ayuda tiene nombres con espacios de más y otros ausentes. No significan lo mismo.

## ¿Para qué?

Dar identidad a cada solicitud y mostrar una lista legible sin reescribir los datos.

## ¿Cómo?

![Recorta espacios → Detecta texto vacío → Muestra un valor alterno](../assets/04-recorrido.svg)

**Entorno:** PostgreSQL, con psql o un editor de consultas, en una sesión de práctica. 

**Antes de ejecutar:** `CREATE TEMP TABLE` prepara datos para la sesión y `PRIMARY KEY` identifica cada ficha. En la salida, `btrim` recorta extremos; `NULLIF` convierte la cadena vacía en `NULL`; `COALESCE` muestra un texto alterno. `IS NULL` mira el nombre original. Sigue las filas 2 y 3 a mano y decide cuál dirá que el original ya era nulo.

```sql
CREATE TEMP TABLE solicitudes_practica (
    id integer PRIMARY KEY,
    nombre text
);
INSERT INTO solicitudes_practica VALUES
    (1, '  Ana  '), (2, '   '), (3, NULL);
SELECT id,
       COALESCE(NULLIF(btrim(nombre), ''), '(sin nombre)') AS para_mostrar,
       nombre IS NULL AS era_nulo
FROM solicitudes_practica
ORDER BY id;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** (1, Ana, false), (2, sin nombre, false), (3, sin nombre, true). psql suele mostrar los booleanos como f y t. La tabla temporal se va al cerrar la sesión.

</details>

## ¿Cuándo usarlo?

Cuando ensayas una estructura o revisas texto importado de un formulario.

## Ensayo guiado

Lista solo los ID cuyo texto no tiene información después del recorte.

### Investiga y modifica

Cambia un texto de espacios por otro nombre y observa las columnas resultantes. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Tabla solicitudes ficticia con (1,'  Sol  '),(2,' '),(3,NULL),(4,'Río').

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Muestra nombres recortados sin alterar tabla. |
| Intermedia | Clasifica nombres ausentes y conserva un indicador de NULL original. |
| Difícil | Distingue ausencia original de espacios y entrega dos listados; justifica por qué ambas se muestran igual pero no guardan lo mismo. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Solicitudes 1/' Luz ',2/' ',3/NULL,4/'Nube': recorta sin modificar.
- **7 días:** Clasifica ausencia textual y NULL original por separado.
- **30 días:** Una app recortó ambos a «sin nombre»; conserva marca de ausencia original y coteja cuatro filas.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental; no ejecutado en PostgreSQL.

[Referencia técnica](https://www.postgresql.org/docs/current/functions-string.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), capítulos 4–7.

[← Anterior](03-tiempo-zonas-e-intervalos.md)

## Comprueba el módulo 1 antes de seguir

Ya exploraste Cliente psql, contexto y rol; numeric y booleano ternario; Instante, zona e intervalo; Tabla, TRIM y NULL. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 01–04](../EVALUACIONES-POR-MODULOS.md#módulo-1) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](01-ubicate-en-una-sesion-de-psql.md) · [Continuar después: capítulo 05](05-altas-y-cambios-con-returning.md)
