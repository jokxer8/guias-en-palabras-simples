# 08 · Recibe un lote en un procedimiento

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

El encargado del taller anota consumos de papel y tinta al cierre. En vez de mandar una orden por cada registro, puede enviar una tabla pequeña y pedir un resumen. En esta práctica crearás una operación reutilizable que solo lee el lote.

## Recupera y prepara

Recuerda variable de tabla y agrupación. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. CREATE TYPE AS TABLE define estructura reutilizable; READONLY significa que procedimiento no modifica el parámetro; EXEC invoca procedimiento.

**Predice antes de ejecutar:** Si dos materiales comparten nombre, cuántas filas devuelve el agrupado? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Las piezas que vas a usar

- `dbo` nombra el esquema, un espacio para organizar objetos. El punto de `dbo.LoteTallerLab08` separa esquema y nombre. `CREATE TYPE ... AS TABLE` define el molde: `nvarchar(30)` admite hasta 30 unidades UTF-16 para texto y `int` admite enteros. `NOT NULL` pide un valor presente. Las comas separan columnas y filas; los paréntesis agrupan sus partes. El prefijo `N` y las comillas simples forman un literal Unicode.
- `CREATE PROCEDURE ... AS` define un procedimiento, una operación almacenada con nombre. `@lote` es el parámetro; el signo `@` marca un nombre de variable o parámetro en T-SQL. `READONLY` permite leer el lote dentro del procedimiento, no modificarlo. `BEGIN` y `END` rodean sus instrucciones. `SET NOCOUNT ON` evita mensajes de filas afectadas; no esconde el resultado.
- `GO` en una línea sola separa lotes de instrucciones en SSMS; no es una instrucción T-SQL que se pase directamente al controlador. `;` termina una instrucción. `DECLARE` crea la variable, `INSERT INTO ... VALUES` la llena y `EXEC` llama al procedimiento. En la llamada, `@lote = @consumos` vincula el nombre del parámetro con la variable que ya tiene filas.
- `SUM` suma unidades. `GROUP BY` agrupa por material y `ORDER BY` fija el orden en que lees el resumen.

## ¿Por qué?

Porque recibir muchas filas con la misma estructura permite aplicar la misma operación sin repetir instrucciones.

## ¿Para qué?

Para distinguir el tipo de tabla (el molde), la variable que guarda filas y el procedimiento que recibe esa variable. En el capítulo 06 agrupaste por área; aquí agruparás los materiales enviados como datos.

![Describe las columnas → Entrega el lote → Resume por material](../assets/08-recorrido.svg)

## ¿Cómo?

Abre una consulta de **SSMS en una base de laboratorio desechable que ya tengas**, no en `master` ni en una base de trabajo. No ejecutes el ejemplo si esos nombres ya existen en la base. Primero define qué columnas tendrá el lote.

~~~sql
CREATE TYPE dbo.LoteTallerLab08 AS TABLE (
  material nvarchar(30) NOT NULL,
  unidades int NOT NULL
);
GO
~~~

Ahora define la operación. `CREATE PROCEDURE` empieza su propio lote. Lee cómo usa dos veces `material`: para mostrarlo y para agrupar las filas que lo comparten.

~~~sql
CREATE PROCEDURE dbo.ResumenTallerLab08
  @lote dbo.LoteTallerLab08 READONLY
AS
BEGIN
  SET NOCOUNT ON;
  SELECT material, SUM(unidades) AS total
  FROM @lote
  GROUP BY material
  ORDER BY material;
END;
GO
~~~

Predice el total para Papel antes de llamar al procedimiento. Ejecuta las tres instrucciones juntas: si pones `GO` después de `DECLARE`, la variable dejará de estar disponible en el lote siguiente.

~~~sql
DECLARE @consumos dbo.LoteTallerLab08;
INSERT INTO @consumos (material, unidades)
VALUES (N'Papel', 4), (N'Tinta', 1), (N'Papel', 3);
EXEC dbo.ResumenTallerLab08 @lote = @consumos;
~~~

Esperas **Papel = 7** y **Tinta = 1**. Si recibes un error de permisos, no pruebes cambiando de usuario ni tocando una base compartida; revisa el ejemplo en lectura o pide una base de práctica. El tipo y el procedimiento quedan en la base desechable; no borres objetos ajenos para repetir la práctica.

## ¿Cuándo usarlo?

Usa un parámetro de tabla cuando una operación recibe varias filas con columnas conocidas. Una vista nombra una consulta para leerla; un procedimiento recibe datos y ejecuta una operación; un disparador responde a un evento. No necesitas cursores ni SQL dinámico para este resumen.

## Ensayo guiado

Escribe una llamada nueva con dos registros de Cartón (2 y 5) y uno de Tinta (3). Anticipa qué filas salen y prueba que no quedaron los datos de la primera llamada.

### Investiga y modifica

Ejecuta una segunda llamada con una variable nueva y compara. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Usa procedimiento de resumen original y lotes A: Papel 2,Papel 3,Tinta 1; B: Cartón 4,Tinta 2.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Entrega el resumen del lote A. |
| Intermedia | Resume B en variable nueva y comprueba que no contiene Papel. |
| Difícil | Compara totales de entrada y salida de cada lote y explica por qué el procedimiento no conserva resultados de llamadas anteriores. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Lote A Papel 1,Papel 4,Tinta 2: agrupa.
- **7 días:** Lote B Tinta 1,Cartón 6: crea variable nueva, compara.
- **30 días:** Un procedimiento de reporte mezcla Papel de A en B. Verifica aislamiento de llamadas y concilia siete unidades por lote.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con las referencias siguientes. Ejecución en SQL Server pendiente.

[Parámetros de tabla](https://learn.microsoft.com/en-us/sql/relational-databases/tables/use-table-valued-parameters-database-engine) · [CREATE PROCEDURE](https://learn.microsoft.com/en-us/sql/t-sql/statements/create-procedure-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), 4, 50 y 66 en la práctica; 17–18, 61–62 y 93 como contraste de objetos y técnicas.

[← Anterior](07-convierte-json-y-xml-en-filas.md)

**Siguiente, después de practicar:** [Capítulo 09](09-compara-lecturas-y-planes-con-un-indice.md).
