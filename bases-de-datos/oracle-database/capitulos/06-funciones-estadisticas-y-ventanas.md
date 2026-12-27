# 06 · Funciones, estadísticas y ventanas

[← Capítulo 05](05-combinaciones-paginacion-y-cte.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Necesitas cliente SQL y una sesión autorizada de Oracle Database de prueba. Usa un esquema desechable y verifica conexión antes de escribir. Para DML desactiva autocommit; no experimentes en producción.

Sin consultar el capítulo anterior: Qué diferencia hay entre fila original y resultado agrupado? Qué hace CTE? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** COUNT cuenta filas o valores según argumento, SUM agrega, AVG promedia; GROUP BY reduce grupos; OVER conserva detalle con ventana; ROW_NUMBER exige orden para ranking estable.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Una tienda ficticia registra ventas por área. A veces necesita un total por área y otras veces quiere mostrar cada venta junto con el total de su área. Hoy aprenderás a distinguir esos dos resultados.

## ¿Por qué?

Una suma sin agrupación responde una pregunta diferente de una suma por área. Una ventana permite conservar el detalle para comparar cada registro con su grupo.

## ¿Para qué?

Calcular sumas, conteos y promedios, y añadir estadísticas a un resultado sin perder sus filas originales.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Las filas se resumen por grupo o conservan su detalle con un total de ventana.](../assets/06-recorrido.svg)

</details>

### Las piezas antes de calcular

- `SUM(importe)` suma los valores no nulos de importe. `AVG(importe)` calcula su promedio sin contar NULL. `COUNT(*)` cuenta filas: el asterisco representa todas las filas, incluso si una columna es nula. `COUNT(importe)` cuenta solo las filas donde ese importe no es NULL. Los paréntesis contienen el argumento de la función.
- `GROUP BY area` reúne filas que comparten área. Cada grupo aporta una fila al resultado. Si seleccionas una columna que no está resumida, debe formar parte de la agrupación en este ejemplo. No es lo mismo que ORDER BY, que ordena la salida.
- `OVER (PARTITION BY area)` define la ventana de una función analítica. La partición aquí es un grupo lógico de consulta, no una división física de una tabla. Con `SUM(importe) OVER (PARTITION BY area)` el total del grupo aparece en cada fila de ese grupo.
- `ROW_NUMBER() OVER (PARTITION BY area ORDER BY importe DESC NULLS LAST, id ASC)` asigna números consecutivos empezando en 1 dentro de cada grupo. No lleva argumento dentro de los primeros paréntesis. `DESC` indica orden de mayor a menor y `NULLS LAST` deja al final los importes desconocidos; el identificador ascendente desempata montos iguales.
- El orden dentro de OVER gobierna el cálculo, pero no asegura el orden visual de la salida: para eso usamos el ORDER BY final.
- Reutiliza WITH, UNION ALL y DUAL del capítulo anterior. NULL representa ausencia de valor, no cero. Un resultado nulo no prueba que no hubo ventas.

### Paso 1: realiza un resumen

Predice el promedio de Libros a partir de las cantidades conocidas; no incluyas NULL como cero. Ejecuta una consulta de solo lectura:

```sql
WITH ventas AS (
    SELECT 1 AS id, 'Libros' AS area, 20 AS importe FROM dual
    UNION ALL SELECT 2, 'Libros', 40 FROM dual
    UNION ALL SELECT 3, 'Libros', NULL FROM dual
    UNION ALL SELECT 4, 'Arte', 30 FROM dual
)
SELECT area, COUNT(*) AS filas, COUNT(importe) AS conocidos,
       SUM(importe) AS total, AVG(importe) AS promedio
FROM ventas
GROUP BY area
ORDER BY area;
```

Se espera:

<details>
<summary>Abre después de registrar tu predicción</summary>

| Área | Filas | Conocidos | Total | Promedio |
|---|---:|---:|---:|---:|
| Arte | 1 | 1 | 30 | 30 |
| Libros | 3 | 2 | 60 | 30 |

</details>
Los valores nulos no cuentan para el promedio. No cambies NULL a cero sin decidir qué significa en tus datos.

### Paso 2: conserva el detalle

```sql
WITH ventas AS (
    SELECT 1 AS id, 'Libros' AS area, 20 AS importe FROM dual
    UNION ALL SELECT 2, 'Libros', 40 FROM dual
    UNION ALL SELECT 3, 'Libros', NULL FROM dual
    UNION ALL SELECT 4, 'Arte', 30 FROM dual
)
SELECT id, area, importe,
       SUM(importe) OVER (PARTITION BY area) AS total_area,
       ROW_NUMBER() OVER (PARTITION BY area ORDER BY importe DESC NULLS LAST, id ASC) AS posicion
FROM ventas
ORDER BY area, posicion;
```

Espera cuatro filas:

<details>
<summary>Abre después de registrar tu predicción</summary>

| ID | Área | Importe | Total del área | Posición |
|---:|---|---:|---:|---:|
| 4 | Arte | 30 | 30 | 1 |
| 2 | Libros | 40 | 60 | 1 |
| 1 | Libros | 20 | 60 | 2 |
| 3 | Libros | NULL | 60 | 3 |

</details>
SUM no elimina el importe desconocido del resultado de ventana. La posición numérica es independiente para cada área. No sumes de nuevo total_area sobre todas las filas: repetirías el mismo total y producirías un resultado incorrecto.

Si recibes un error de agrupación al añadir id al primer SELECT, comprueba que no confundes un resumen con una ventana. Para ver el identificador, utiliza la segunda forma.

## ¿Cuándo usarlo?

Agrupa para producir indicadores por categoría; usa ventanas para comparar cada registro con su categoría o asignar posiciones. Para informes reales, define cómo se tratarán valores desconocidos y empates antes de calcular.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Calcula total y promedio para 10,20 de un grupo. | Cantidad, suma y promedio corresponden a los dos valores de entrada. |
| Intermedio | Dos grupos A:3,5 y B:2,8; resume cantidad, total y promedio. | Entrega las tres métricas por grupo y contrasta los dos grupos sin mezclar categorías. |
| Difícil | Asigna IDs 1/3 y 2/5 al grupo A, 3/2 y4/8 al B. Añade ID5/A/5, ordena ventana por importe descendente e ID ascendente; compara detalle original contra resumen. | El ranking resuelve empate por ID, el detalle conserva filas y el resumen se reduce por grupos. |

[Pistas progresivas](../practicas/06-pistas.md) · [Rectifica tus resultados](../practicas/06-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. COUNT cuenta filas o valores según argumento, SUM agrega, AVG promedia. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Añade a la CTE una venta 5 del área Arte por 30. Sin ejecutar, calcula el conteo, suma y promedio de Arte; después adapta ambas consultas. Explica por qué el empate se resuelve mediante el identificador y cuántas filas tendrá el resumen frente al detalle.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en Oracle Database pendiente. Los resultados son esperados.

[Funciones de agregación](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Aggregate-Functions.html) · [Funciones analíticas](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Analytic-Functions.html) · [ROW_NUMBER](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/ROW_NUMBER.html)

[← Capítulo 05](05-combinaciones-paginacion-y-cte.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Grupo A importes 0,8: calcula cantidad, suma y promedio.
- **7 días:** Grupo B 4,4; compara métricas por grupo.
- **30 días:** Añade A ID3 importe8 y usa ranking con desempate ID. Explica por qué detalle conserva tres de A aunque resumen da una fila.

Cuando completes los capítulos 05–08, usa también la [evaluación acumulativa del módulo 2](../evaluaciones/EVALUACIONES.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 07](07-operaciones-de-filas-y-transacciones.md).
