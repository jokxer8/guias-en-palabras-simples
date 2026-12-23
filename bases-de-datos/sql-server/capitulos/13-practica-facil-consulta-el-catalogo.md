# 13 · Práctica fácil: consulta el catálogo

[Inicio](../README.md) · [← Anterior](12-separa-roles-privacidad-y-operacion.md) · [Índice](README.md) · [Siguiente →](14-practica-intermedia-reporte-de-movimientos.md)

Un taller ficticio necesita identificar qué piezas están por agotarse. Pondrás a prueba tus consultas sin tocar inventarios de verdad. También repasarás decisiones de almacenamiento, mantenimiento y protección.

## Antes de escribir

En SSMS abre una ventana de consulta nueva sobre tu base de laboratorio. `CREATE TABLE #piezas` crea una tabla temporal local a tu sesión; el símbolo `#` identifica esa clase de tabla. `nvarchar(40)` permite texto Unicode de hasta 40 pares de bytes (no siempre 40 caracteres); `int` números enteros. `INSERT INTO … VALUES` agrega los valores; N antes de las comillas conserva Unicode. `SELECT` elige las columnas, `FROM` indica la tabla, `WHERE` filtra, `<` significa menor que sin incluir el límite y `ORDER BY` ordena de menor a mayor. Comas separan columnas o filas; el punto y coma termina cada instrucción. `COUNT(*)` cuenta filas y `SUM(existencias)` suma la columna. `*` significa todas las filas dentro de COUNT.

## ¿Por qué?

No todas las piezas necesitan reposición; un filtro mal elegido puede hacer que se compre de más o se ignore una pieza.

## ¿Para qué?

Para aplicar filtros y verificar totales de un catálogo de prueba.

## ¿Cómo?

![Prepara tres piezas → Filtra existencias bajas → Comprueba listado y suma](../assets/13-practica-facil-consulta-el-catalogo.svg)

Predice la salida antes de ejecutar. Usa una sesión nueva; si el nombre temporal ya existe, abre otra ventana en vez de borrar una tabla.

```sql
CREATE TABLE #piezas (nombre nvarchar(40), existencias int);
INSERT INTO #piezas VALUES (N'cable', 8), (N'fusible', 2), (N'soporte', 4);
SELECT nombre, existencias FROM #piezas
WHERE existencias < 5 ORDER BY existencias;
SELECT COUNT(*), SUM(existencias) FROM #piezas;
```

Debes ver fusible 2 y soporte 4, en ese orden; el total es 3 filas y 14 unidades. Si el cable aparece, revisa la condición. Si faltan columnas, revisa los nombres y asegúrate de que sigues en la ventana que creó la tabla temporal.

## ¿Cuándo usarlo?

Cuando preparas un primer listado de reposición o quieres revisar si un reporte devuelve lo que pediste.

## Práctica

En otra sesión crea arandela 3, tuerca 5 y tornillo 1. Muestra las piezas con menos de 3 unidades y calcula el total. Después redacta una comprobación sencilla por cada bloque: instancia/base, tipo Unicode, alias/orden, fecha y condición, esquema y clave, combinación y resumen, JSON/XML, procedimiento, índice, transacción, respaldo y permisos. Usa el índice para recuperar lo aprendido; los temas que requieran permisos administrativos se describen, no se ejecutan aquí.

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Validación:** revisión documental. No se ejecutaron las consultas ni se comprobó el entorno del motor; los resultados son esperados.

[SELECT T-SQL](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql) · [CREATE TABLE](https://learn.microsoft.com/en-us/sql/t-sql/statements/create-table-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/).

[← Anterior](12-separa-roles-privacidad-y-operacion.md) · [Índice](README.md) · [Siguiente →](14-practica-intermedia-reporte-de-movimientos.md)
