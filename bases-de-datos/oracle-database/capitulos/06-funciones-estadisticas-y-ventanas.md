# 06 · Funciones, estadísticas y ventanas

[← Capítulo 05](05-combinaciones-paginacion-y-cte.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 07](07-operaciones-de-filas-y-transacciones.md)

## Empieza por la idea

Una tienda ficticia registra ventas por área. A veces necesita un total por área y otras veces quiere mostrar cada venta junto con el total de su área. Hoy aprenderás a distinguir esos dos resultados.

## ¿Por qué?

Una suma sin agrupación responde una pregunta diferente de una suma por área. Una ventana permite conservar el detalle para comparar cada registro con su grupo.

## ¿Para qué?

Calcular sumas, conteos y promedios, y añadir estadísticas a un resultado sin perder sus filas originales.

## ¿Cómo?

![Las filas se resumen por grupo o conservan su detalle con un total de ventana.](../assets/06-recorrido.svg)

### Las piezas antes de calcular

- `SUM(importe)` suma los valores no nulos de importe. `AVG(importe)` calcula su promedio sin contar NULL. `COUNT(*)` cuenta filas: el asterisco representa todas las filas, incluso si una columna es nula. `COUNT(importe)` cuenta solo las filas donde ese importe no es NULL. Los paréntesis contienen el argumento de la función.
- `GROUP BY area` reúne filas que comparten área. Cada grupo aporta una fila al resultado. Si seleccionas una columna que no está resumida, debe formar parte de la agrupación en este ejemplo. No es lo mismo que ORDER BY, que ordena la salida.
- `OVER (PARTITION BY area)` define la ventana de una función analítica. La partición aquí es un grupo lógico de consulta, no una división física de una tabla. Con `SUM(importe) OVER (PARTITION BY area)` el total del grupo aparece en cada fila de ese grupo.
- `ROW_NUMBER() OVER (PARTITION BY area ORDER BY importe DESC NULLS LAST, id ASC)` asigna números consecutivos empezando en 1 dentro de cada grupo. No lleva argumento dentro de los primeros paréntesis. `DESC` indica orden de mayor a menor y `NULLS LAST` deja al final los importes desconocidos; el identificador ascendente desempata montos iguales.
- El orden dentro de OVER gobierna el cálculo, pero no asegura el orden visual de la salida: para eso usamos el ORDER BY final.
- Reutiliza WITH, UNION ALL y DUAL del capítulo anterior. NULL representa ausencia de valor, no cero. Un resultado nulo no prueba que no hubo ventas.

### Paso 1: realiza un resumen

Predice si el promedio de Libros será 20 o 30. Ejecuta una consulta de solo lectura:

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

| Área | Filas | Conocidos | Total | Promedio |
|---|---:|---:|---:|---:|
| Arte | 1 | 1 | 30 | 30 |
| Libros | 3 | 2 | 60 | 30 |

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

| ID | Área | Importe | Total del área | Posición |
|---:|---|---:|---:|---:|
| 4 | Arte | 30 | 30 | 1 |
| 2 | Libros | 40 | 60 | 1 |
| 1 | Libros | 20 | 60 | 2 |
| 3 | Libros | NULL | 60 | 3 |

SUM no elimina el importe desconocido del resultado de ventana. La posición numérica es independiente para cada área. No sumes de nuevo total_area sobre todas las filas: repetirías el mismo total y producirías un resultado incorrecto.

Si recibes un error de agrupación al añadir id al primer SELECT, comprueba que no confundes un resumen con una ventana. Para ver el identificador, utiliza la segunda forma.

## ¿Cuándo usarlo?

Agrupa para producir indicadores por categoría; usa ventanas para comparar cada registro con su categoría o asignar posiciones. Para informes reales, define cómo se tratarán valores desconocidos y empates antes de calcular.

### Practica y comprueba

Añade a la CTE una venta 5 del área Arte por 30. Sin ejecutar, calcula el conteo, suma y promedio de Arte; después adapta ambas consultas. Explica por qué el empate se resuelve mediante el identificador y cuántas filas tendrá el resumen frente al detalle.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en Oracle Database pendiente. Los resultados son esperados.

[Funciones de agregación](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Aggregate-Functions.html) · [Funciones analíticas](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Analytic-Functions.html) · [ROW_NUMBER](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/ROW_NUMBER.html)

[← Capítulo 05](05-combinaciones-paginacion-y-cte.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 07](07-operaciones-de-filas-y-transacciones.md)
