# 09 · Compara lecturas y planes con un índice

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Cada día el taller busca movimientos de un solo material. Con pocos registros puedes recorrer toda la lista; con muchos, un índice puede ayudar. Compararás la misma consulta antes y después sin confundir «menor costo» con «resultado diferente».

## Recupera y prepara

Recuerda condición de filtro y SUM. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. SET STATISTICS IO informa lecturas; índice INCLUDE agrega columnas para cubrir consulta; no garantiza que motor lo use.

**Predice antes de ejecutar:** Por qué la búsqueda de Papel puede ser diferente de Tinta? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Las piezas que vas a usar

- `#` señala una tabla temporal local en esta sesión. `IDENTITY(1, 1)` genera un ID comenzando en 1 y avanzando de uno en uno; `PRIMARY KEY` identifica cada movimiento. `nvarchar(30)` guarda texto Unicode; `N'Papel'` es un valor literal Unicode. Las comas separan columnas o valores, los paréntesis agrupan y `;` termina una instrucción.
- `DECLARE` presenta una variable `@i` y `WHILE ... BEGIN ... END` repite las instrucciones mientras se cumpla `<=`, «menor o igual». `SET @i = @i + 1` avanza el contador; el operador `%` calcula el resto y `CASE WHEN ... THEN ... ELSE ... END` selecciona el material. Un resto 0 al dividir por 100 marca cada registro número 100.
- `SET STATISTICS IO ON` activa la medición de lecturas para la sesión y `OFF` la desactiva al final. En SSMS, **Mensajes** muestra `logical reads`. **Incluir plan de ejecución real** agrega el plan de las instrucciones ejecutadas. Actívalo después de poblar la tabla para no generar cientos de planes.
- `CREATE INDEX ... ON` crea una estructura de búsqueda sobre `material`. `INCLUDE` añade `unidades` al índice, de modo que el motor puede obtener la columna de la suma sin volver a la tabla si elige ese índice. El plan puede mostrar un recorrido (Scan) o una búsqueda (Seek); ninguno es garantía absoluta de rapidez.

## ¿Por qué?

Porque un índice ocupa espacio y también se mantiene al escribir. Se añade por una consulta medible, no por una impresión.

## ¿Para qué?

Para leer una consulta con tres evidencias separadas: resultado, lecturas lógicas y plan. Una lectura lógica es un acceso a una página de datos en memoria; no es un cronómetro.

![Mide las lecturas de partida → Añade un índice → Compara datos y plan](../assets/09-recorrido.svg)

## ¿Cómo?

En SSMS, abre una conexión a una base **solo de laboratorio**. Usa una consulta nueva con una tabla de esta sesión. No trabajes sobre movimientos reales.

~~~sql
CREATE TABLE #MovimientosLab09 (
  id int IDENTITY(1, 1) PRIMARY KEY,
  material nvarchar(30) NOT NULL,
  unidades int NOT NULL
);
DECLARE @i int = 1;
WHILE @i <= 1000
BEGIN
  INSERT INTO #MovimientosLab09 (material, unidades)
  VALUES (CASE WHEN @i % 100 = 0 THEN N'Papel' ELSE N'Tinta' END, 1);
  SET @i = @i + 1;
END;
~~~

Si hay un Papel cada 100 identificadores, predice cuántos habrá en 1000. Ahora, en la **misma pestaña**, activa el plan real si tu cuenta de laboratorio puede mostrarlo y corre solo la primera medición. `WHERE` filtra y `SUM` suma las unidades.

~~~sql
SET STATISTICS IO ON;
SELECT SUM(unidades) AS total_papel
FROM #MovimientosLab09 WHERE material = N'Papel';
~~~

Anota el total y las lecturas del `SELECT`, no las de preparar la tabla. Luego añade el índice y repite.

~~~sql
CREATE INDEX IX_MovimientosLab09_Material
ON #MovimientosLab09 (material) INCLUDE (unidades);

SELECT SUM(unidades) AS total_papel
FROM #MovimientosLab09 WHERE material = N'Papel';
SET STATISTICS IO OFF;
~~~

<details>
<summary>Contrasta después de anotar tu predicción</summary>

El resultado debe ser **10 las dos veces**. Las lecturas y el plan pueden variar con el entorno. Si el optimizador recorre la tabla o el índice, no fuerces otro plan: registra lo que viste. Cierra esa pestaña de laboratorio al terminar.

</details>

## ¿Cuándo usarlo?

Mide antes y después de añadir un índice. Query Store conserva historia de consultas, planes y uso cuando ya está habilitado en la base; el plan real y Mensajes describen esta ejecución. No actives Query Store ni alteres configuraciones de una base compartida para realizar esta práctica.

## Ensayo guiado

Predice el total para Tinta y repite la lectura cambiando solo el material. Compara el plan y reflexiona por qué una búsqueda de casi todas las filas puede comportarse distinto.

### Investiga y modifica

Cambia solamente el material consultado y conserva mismos datos e índice. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Tabla temporal del ejemplo con 1000 filas, Papel cada 100, resto Tinta, unidades 1.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Calcula total Papel sin índice. |
| Intermedia | Compara la misma salida y lecturas con índice. |
| Difícil | Repite para Tinta y registra por separado resultado lógico y plan; explica por qué una consulta poco selectiva puede no usar índice. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Tabla temporal 1000 filas, Papel 20 y resto Cartón, unidades 1: resultado consulta Papel.
- **7 días:** Misma consulta con índice, guarda logical reads reales si entorno autorizado.
- **30 días:** Repite Cartón: resultado 980, índice podría no ayudar; separa resultado de costo y no afirmes mejora sin medición.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con las referencias siguientes. Ejecución en SQL Server pendiente.

[SET STATISTICS IO](https://learn.microsoft.com/en-us/sql/t-sql/statements/set-statistics-io-transact-sql) · [Query Store](https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitoring-performance-by-using-the-query-store) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), 59 y 84–86 para medir y distinguir plan e historia. Particiones (49), texto completo (60), columnstore (81) y DBCC (98) son herramientas distintas; no se usan ni configuran en este caso.

[← Anterior](08-recibe-un-lote-en-un-procedimiento.md)

## Comprueba el módulo 2 antes de seguir

Ya exploraste Esquema, IDENTITY y SEQUENCE; LEFT JOIN y conteo de tickets; OPENJSON y nodes; Parámetro tabla y procedimiento; Índice, estadísticas IO y plan. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 05–09](../EVALUACIONES-POR-MODULOS.md#módulo-2) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](05-esquemas-claves-y-numeracion.md) · [Continuar después: capítulo 10](10-agrupa-cambios-con-una-transaccion.md)
