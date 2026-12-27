# 14 · Práctica intermedia: reporte de movimientos

[Inicio](../README.md) · [← Anterior](13-practica-facil-consulta-el-catalogo.md) · [Índice](README.md)

Un taller necesita entender cuántas unidades entraron y salieron de cada pieza. Ver solo el saldo no permite comprobar cómo se obtuvo. Vamos a construir un informe que conserva incluso las piezas sin movimientos y compara el detalle con el total.

## Recupera y prepara

Recuerda LEFT JOIN y SUM con CASE. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. CASE separa entradas positivas y salidas negativas; el signo menos convierte salida en cantidad positiva; COALESCE transforma suma NULL en cero para informe.

**Predice antes de ejecutar:** Una pieza sin movimientos debe desaparecer del informe? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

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

## Ensayo guiado

En otra ventana registra arandela (id 1), tuerca (2), tornillo (3). Movimientos: arandela +10, -4, -2; tuerca +7, -1; tornillo ninguno. Elabora el mismo informe e identifica qué pieza tuvo más salidas. Comprueba que suma de netos del informe coincide con el total de movimientos, y explica qué pasaría si se sustituyera LEFT JOIN por INNER JOIN (solo conserva coincidencias).

### Investiga y modifica

Cambia solo el filtro de signo y compara total de entradas y salidas. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Piezas 1 cable,2 fusible,3 soporte; movimientos 1/+6,1/−4,2/+3,2/−3.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Muestra total neto por pieza conservando las sin movimientos. |
| Intermedia | Calcula entradas y salidas por separado para cada pieza. |
| Difícil | Reconcilia netos con suma global y explica por qué neto cero no significa ausencia de actividad en fusible. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Piezas A,B,C; movimientos A+8,A−3,B+2,B−2: neto por pieza.
- **7 días:** Calcula entradas/salidas por separado y conserva C sin movimientos.
- **30 días:** B y C tienen neto 0. Distingue actividad registrada de ausencia y reconcilia neto global cinco.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental; ejecución en el motor y verificación del entorno pendientes. Los resultados descritos son esperados, no medidos.

[GROUP BY](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-group-by-transact-sql) · [CASE](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/case-transact-sql).

[← Anterior](13-practica-facil-consulta-el-catalogo.md) · [Índice](README.md)

**Siguiente, después de practicar:** [Capítulo 15](15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md).
