# 09 · Compara lecturas y planes con un índice

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Cada día el taller busca movimientos de un solo material. Con pocos registros puedes recorrer toda la lista; con muchos, un índice puede ayudar. Compararás la misma consulta antes y después sin confundir «menor costo» con «resultado diferente».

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

El resultado debe ser **10 las dos veces**. Las lecturas y el plan pueden variar con el entorno. Si el optimizador recorre la tabla o el índice, no fuerces otro plan: registra lo que viste. Cierra esa pestaña de laboratorio al terminar.

## ¿Cuándo usarlo?

Mide antes y después de añadir un índice. Query Store conserva historia de consultas, planes y uso cuando ya está habilitado en la base; el plan real y Mensajes describen esta ejecución. No actives Query Store ni alteres configuraciones de una base compartida para realizar esta práctica.

## Practica y comprueba

Predice el total para Tinta y repite la lectura cambiando solo el material. Compara el plan y reflexiona por qué una búsqueda de casi todas las filas puede comportarse distinto.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Validación:** Revisión documental con las referencias siguientes. Ejecución en SQL Server pendiente.

[SET STATISTICS IO](https://learn.microsoft.com/en-us/sql/t-sql/statements/set-statistics-io-transact-sql) · [Query Store](https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitoring-performance-by-using-the-query-store) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), 59 y 84–86 para medir y distinguir plan e historia. Particiones (49), texto completo (60), columnstore (81) y DBCC (98) son herramientas distintas; no se usan ni configuran en este caso.

[← Anterior](08-recibe-un-lote-en-un-procedimiento.md) · [Siguiente →](10-agrupa-cambios-con-una-transaccion.md)
