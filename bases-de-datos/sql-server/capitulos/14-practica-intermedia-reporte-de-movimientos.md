# 14 · Práctica intermedia: reporte de movimientos

[Inicio](../README.md) · [← Anterior](13-practica-facil-consulta-el-catalogo.md) · [Índice](README.md) · [Siguiente →](15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md)

Un taller necesita entender cuántas unidades entraron y salieron de cada pieza. Ver solo el saldo no permite comprobar cómo se obtuvo. Vamos a construir un informe que conserva incluso las piezas sin movimientos y compara el detalle con el total.

## Antes de escribir

En SSMS abre una ventana nueva sobre una base de laboratorio. `#` identifica una tabla temporal local; `int` guarda enteros y `nvarchar(40)` texto Unicode; `N'...'` conserva texto Unicode. `PRIMARY KEY` impide repetir identificadores. Comas separan columnas y valores, paréntesis agrupan argumentos y el punto y coma termina sentencias. `INSERT INTO … VALUES` agrega filas; una cantidad negativa representa salida y una positiva entrada. `AS` asigna alias y el punto separa alias y columna. `LEFT JOIN` conserva todas las piezas de la izquierda aunque no tengan movimientos; `ON` establece la igualdad de identificadores (`=` compara). `CASE WHEN ... THEN ... ELSE ... END` elige un valor según condición. `>` y `<` excluyen cero; `-` cambia el signo cuando precede a la cantidad. `SUM` agrega, `COALESCE` sustituye NULL por cero, `GROUP BY` reúne por pieza y `ORDER BY` ordena el resultado.

## ¿Por qué?

Si ignoramos las piezas sin movimiento o confundimos entradas y salidas, el informe deja de ser confiable.

## ¿Para qué?

Para calcular entradas, salidas positivas y saldo neto por pieza y cotejarlo con el detalle.

## ¿Cómo?

![Catálogo y movimientos → Combina y agrupa → Entradas, salidas, neto](../assets/14-practica-intermedia-reporte-de-movimientos.svg)

Crea catálogo y movimientos, imagina la combinación de filas, predice las tres salidas por pieza y luego ejecuta el informe. No borres tablas si ya existen; abre otra ventana.

```sql
CREATE TABLE #piezas (id int PRIMARY KEY, nombre nvarchar(40));
CREATE TABLE #movimientos (pieza int, cantidad int);
INSERT INTO #piezas VALUES (1,N'cable'), (2,N'fusible'), (3,N'soporte');
INSERT INTO #movimientos VALUES (1,8), (1,-3), (2,4), (2,-1);
SELECT p.nombre,
 SUM(CASE WHEN m.cantidad > 0 THEN m.cantidad ELSE 0 END) AS entradas,
 SUM(CASE WHEN m.cantidad < 0 THEN -m.cantidad ELSE 0 END) AS salidas,
 COALESCE(SUM(m.cantidad),0) AS neto
FROM #piezas AS p LEFT JOIN #movimientos AS m ON p.id = m.pieza
GROUP BY p.id,p.nombre ORDER BY p.id;
SELECT SUM(cantidad) AS neto_general FROM #movimientos;
```

Cable: 8, 3, 5; fusible: 4, 1, 3; soporte: 0, 0, 0. Neto general 8. Si soporte no aparece, revisa LEFT JOIN; si las salidas son negativas, revisa el cambio de signo. Neto no es inventario final salvo que el saldo inicial sea cero.

## ¿Cuándo usarlo?

Al preparar reportes de movimientos y detectar diferencias antes de emitir indicadores; en datos reales también debes validar claves, movimientos huérfanos y saldo inicial.

## Práctica

En otra ventana registra arandela (id 1), tuerca (2), tornillo (3). Movimientos: arandela +10, -4, -2; tuerca +7, -1; tornillo ninguno. Elabora el mismo informe e identifica qué pieza tuvo más salidas. Comprueba que suma de netos del informe coincide con el total de movimientos, y explica qué pasaría si se sustituyera LEFT JOIN por INNER JOIN (solo conserva coincidencias).

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Validación:** revisión documental; ejecución en el motor y verificación del entorno pendientes. Los resultados descritos son esperados, no medidos.

[GROUP BY](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-group-by-transact-sql) · [CASE](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/case-transact-sql).

[← Anterior](13-practica-facil-consulta-el-catalogo.md) · [Índice](README.md) · [Siguiente →](15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md)
