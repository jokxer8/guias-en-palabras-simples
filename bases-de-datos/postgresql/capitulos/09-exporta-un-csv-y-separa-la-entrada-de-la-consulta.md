# 09 · Exporta un CSV y separa la entrada de la consulta

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

El equipo de la estación pide una hoja con los puntos que tienen cierta cantidad de plazas libres. La consulta define qué filas entran; el CSV solo cambia cómo se guardan. Aprenderás a cambiar el dato que pide el informe sin volver a construir la consulta.

## Recupera y prepara

Recuerda filtros, parámetros y consola psql. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. PREPARE fija SQL con parámetro $1; EXECUTE suministra valor; \copy actúa en el cliente, archivo CSV contiene encabezado y datos.

**Predice antes de ejecutar:** Qué estaciones superan un mínimo de tres plazas? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Las piezas que vas a usar

- Un **parámetro** es un lugar reservado para un dato. `PREPARE ... (integer) AS` da nombre a la consulta y declara que recibe un entero. `$1` es su primer dato; `EXECUTE ... (2)` le entrega 2. Esto sirve en esta sesión de PostgreSQL; en una aplicación se usa la función de parámetros del controlador.
- `>=` significa «mayor o igual». `VALUES` aporta filas inventadas; dentro de cada paréntesis las comas separan columnas y entre paréntesis separan filas. Las comillas simples señalan texto. `ORDER BY` fija el orden.
- `\copy` empieza con barra invertida porque es una orden de **psql**, no una instrucción SQL que enviaría cualquier editor. `TO` indica el archivo de salida del equipo donde corre psql. `FORMAT csv` separa campos en un CSV y `HEADER true` añade sus nombres en la primera línea. Escribe la orden completa en una sola línea y sin punto y coma.

## ¿Por qué?

Porque la misma regla puede servir para varios informes y porque una pantalla no siempre es el mejor lugar para compartir un resultado.

## ¿Para qué?

Para exportar dos columnas desde psql y entender qué enviaría una aplicación como parámetro. No necesitas instalar Java ni programar una app para esta práctica.

![Elige filas con un parámetro → Ordena el resultado → Exporta al equipo cliente](../assets/09-recorrido.svg)

## ¿Cómo?

Desde psql, en una carpeta de práctica donde puedas escribir y sin un archivo llamado `estaciones-lab09.csv`, prepara los datos y la regla. Antes de ejecutar con el valor 2, identifica si el límite incluye Norte.

~~~sql
CREATE TEMP TABLE estaciones_lab09 (nombre text, plazas integer);
INSERT INTO estaciones_lab09 VALUES ('Norte', 2), ('Este', 0), ('Sur', 4);
PREPARE minimo_plazas_lab09 (integer) AS
  SELECT nombre, plazas FROM estaciones_lab09 WHERE plazas >= $1 ORDER BY nombre;
EXECUTE minimo_plazas_lab09 (2);
~~~

Deben verse **Norte, 2** y **Sur, 4**. El archivo de exportación usará el mismo criterio con el valor fijo 2. Ejecuta la orden en psql, no la escribas en una celda del CSV.

~~~text
\copy (SELECT nombre, plazas FROM estaciones_lab09 WHERE plazas >= 2 ORDER BY nombre) TO 'estaciones-lab09.csv' WITH (FORMAT csv, HEADER true)
~~~

Abre el archivo con un editor de texto. Debe empezar por `nombre,plazas`, seguido de `Norte,2` y `Sur,4`. Si no se creó, revisa la carpeta desde la que abriste psql y sus permisos. No usaste la carpeta del servidor.

**Puente a una app:** un formulario enviaría el mínimo como dato al controlador; enviaría el texto de la consulta por separado. La forma de escribir el marcador depende del controlador: por ejemplo, una API de PostgreSQL como libpq admite `$1` con valores separados. No pegues la entrada de un formulario en el texto SQL.

## ¿Cuándo usarlo?

Usa un CSV para entregar un resultado tabular; usa parámetros para repetir una consulta con datos distintos. El CSV no es un respaldo de permisos, tipos y reglas del motor.

## Ensayo guiado

Sin copiar el archivo anterior, predice qué filas sobrevivirían con mínimo 3. Comprueba ese filtro con la consulta preparada y exporta el caso en un archivo nuevo. Conserva el encabezado y compara el recuento con la consulta.

### Investiga y modifica

Cambia el mínimo en la consulta preparada sin reescribirla; compara con CSV nuevo. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Estaciones del ejemplo más Oeste 3 y Centro 1; las filas del ejemplo son Norte 2, Este 0 y Sur 4.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Ejecuta consulta preparada con mínimo 3. |
| Intermedia | Exporta el mismo criterio a CSV nuevo; compara filas y encabezado. |
| Difícil | Compara con mínimo 5 y explica por qué un CSV con encabezado pero sin datos no es necesariamente error; no sobrescribas archivos. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Estaciones Sol/4,Río/3,Monte/0: ejecuta consulta preparada mínimo 3.
- **7 días:** Exporta ese criterio a archivo nuevo, coteja filas y encabezado.
- **30 días:** Mínimo 5 devuelve ninguna fila. Explica por qué CSV con encabezado solo no demuestra fallo y conserva archivo anterior.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con las referencias siguientes. Ejecución en PostgreSQL pendiente.

[psql y \copy](https://www.postgresql.org/docs/current/app-psql.html) · [PREPARE](https://www.postgresql.org/docs/current/sql-prepare.html) · [Parámetros en libpq](https://www.postgresql.org/docs/current/libpq-exec.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), 17 (exportación), 25 (acceso desde código) y 26 (puente a un cliente Java, sin instalar ni conectar uno).

[← Anterior](08-calcula-el-estado-con-un-disparador.md)

## Comprueba el módulo 2 antes de seguir

Ya exploraste Identidad, RETURNING y rollback; JSONB, extracción y agrupación; CTE, ROW_NUMBER y empate; Disparador y estado derivado; PREPARE, CSV y resultado vacío. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 05–09](../EVALUACIONES-POR-MODULOS.md#módulo-2) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](05-altas-y-cambios-con-returning.md) · [Continuar después: capítulo 10](10-limita-un-rol-a-los-datos-que-necesita.md)
