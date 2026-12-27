# 07 · Organiza consultas con CTE y ventanas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda ORDER BY con desempate y agrupación. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. WITH nombra una expresión de tabla; ROW_NUMBER asigna posición dentro de PARTITION BY; el filtro de posición se aplica en una consulta exterior.

**Predice antes de ejecutar:** Si hay empate de monto qué columna decide el primer puesto? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Numerar ventas sin perder el detalle

Quieres un ranking dentro de cada zona, pero debes conservar cada venta y su importe. En el segundo ejemplo usarás una consulta que construye su siguiente fila a partir de la anterior.

## ¿Por qué?

En un informe necesitas tanto ver cada venta como entender su posición dentro de un grupo. Una suma por grupo ocultaría el detalle.

## ¿Para qué?

Una CTE (`WITH`) nombra un paso para esa consulta. Una ventana agrega información sin fusionar las filas. Una CTE recursiva genera una cadena mediante un inicio, un avance y un límite.

## ¿Cómo?

![Nombra el conjunto → Numera por zona → Filtra en otro paso](../assets/07-recorrido.svg)

**Antes de ejecutar:** Una CTE con `WITH` es un conjunto nombrado para la consulta. `ROW_NUMBER()` asigna posiciones; `PARTITION BY` reinicia la cuenta en cada zona y `ORDER BY` fija el orden. En la CTE recursiva, `SELECT 1` arranca y `n < 3` impide seguir después del 3. Señala qué ID gana en cada zona y por qué la cuenta no llega a 4.

Lee las dos consultas por separado y luego ejecútalas en `psql`. En el ranking, `id` desempata cuando se repite el monto.

```sql
WITH ventas(id,zona,monto) AS (
  VALUES (1,'norte',20),(2,'norte',50),(3,'sur',12)
)
SELECT id,zona,monto,
       ROW_NUMBER() OVER (PARTITION BY zona ORDER BY monto DESC,id) AS posicion
FROM ventas ORDER BY zona,posicion;

WITH RECURSIVE niveles(n) AS (
  SELECT 1
  UNION ALL SELECT n+1 FROM niveles WHERE n<3
)
SELECT n FROM niveles ORDER BY n;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Ventas: 2/norte/50/1, 1/norte/20/2, 3/sur/12/1. Recursión: 1, 2 y 3.

</details>

## ¿Cuándo usarlo?

Usa CTE para aclarar pasos; ventana para conservar el detalle; recursión solo si un paso depende del anterior y puedes limitar los casos. En jerarquías reales debes prevenir ciclos.

## Ensayo guiado

Muestra únicamente la venta de mayor monto por zona.

### Investiga y modifica

Cambia orden del ranking de DESC a ASC y compara ganadores. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Ventas 1/norte/20,2/norte/50,3/sur/12,4/norte/50,5/sur/30.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Numera todas las ventas por zona y monto descendente. |
| Intermedia | Selecciona mayor venta por zona con desempate ID. |
| Difícil | En contraste, obtén la menor venta por zona y explica por qué filtrar antes de ordenar puede cambiar el conjunto. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Ventas 9/norte/10,2/norte/10,8/sur/7,3/sur/5: numera por zona y monto DESC con ID ASC.
- **7 días:** Primer puesto por zona y menor puesto en segunda salida.
- **30 días:** Si filtras monto >=8 antes de numerar, Sur desaparece; explica diferencias entre conjunto filtrado y numerado completo.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisado con la referencia técnica. Ejecución de este ejemplo en PostgreSQL pendiente.

[Referencia técnica](https://www.postgresql.org/docs/current/queries-with.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), capítulos 12–14.

[← Anterior](06-lee-y-resume-atributos-jsonb.md)

**Siguiente, después de practicar:** [Capítulo 08](08-calcula-el-estado-con-un-disparador.md).
