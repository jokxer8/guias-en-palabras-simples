# 08 · Recibe un lote en un procedimiento

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

El encargado del taller anota consumos de papel y tinta al cierre. En vez de mandar una orden por cada registro, puede enviar una tabla pequeña y pedir un resumen. En esta práctica crearás una operación reutilizable que solo lee el lote.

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

## Practica y comprueba

Escribe una llamada nueva con dos registros de Cartón (2 y 5) y uno de Tinta (3). Anticipa qué filas salen y prueba que no quedaron los datos de la primera llamada.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** Revisión documental con las referencias siguientes. Ejecución en SQL Server pendiente.

[Parámetros de tabla](https://learn.microsoft.com/en-us/sql/relational-databases/tables/use-table-valued-parameters-database-engine) · [CREATE PROCEDURE](https://learn.microsoft.com/en-us/sql/t-sql/statements/create-procedure-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), 4, 50 y 66 en la práctica; 17–18, 61–62 y 93 como contraste de objetos y técnicas.

[← Anterior](07-convierte-json-y-xml-en-filas.md) · [Siguiente →](09-compara-lecturas-y-planes-con-un-indice.md)
