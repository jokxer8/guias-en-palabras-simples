# 02 · Nombra columnas y entiende los tipos y NULL

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Cuándo cero y sin datos significan cosas distintas

En el inventario, cero significa que alguien anotó que no hubo revisiones. `NULL` significa que no hay un valor registrado. La consulta comprobará esta diferencia sin adivinar por qué falta el dato.

## ¿Por qué?

Para saber si el reloj de la sala se revisó, una celda vacía no basta: puede significar cero revisiones o que nadie registró el dato.

## ¿Para qué?

Distinguir los nombres de columnas, los tipos de datos y un valor que no está registrado.

## ¿Cómo?

![Código como texto → Conteo como entero → NULL: sin registro](../assets/02-recorrido.svg)

El dato se escribe como texto (`'007'`) y la columna `TEXT` lo conserva así; por eso no pierde sus ceros. `INTEGER` representa un conteo. `AS` cambia la etiqueta del resultado, no el nombre guardado en la tabla. En SQLite, el tipo declarado orienta el almacenamiento; una tabla ordinaria no hace obligatorio el tipo de todas las entradas.

Abre una sesión de práctica nueva en SQLite. Ejecuta el bloque completo; la tabla es temporal y no necesitas datos reales.

**Antes de ejecutar:** Antes del ejemplo: `AS` da un nombre de salida a una columna y `WHERE` decide qué filas pasan. `IS NULL` busca la ausencia: no se compara con `=`. Mira las tres filas e identifica el código que pasará y el que quedará fuera aunque su total también parezca vacío en algunos informes.

```sql
CREATE TEMPORARY TABLE inventario (codigo TEXT, revisiones INTEGER);
INSERT INTO inventario VALUES ('007', 0), ('042', NULL), ('105', 2);
SELECT codigo AS etiqueta, revisiones AS total_registrado
FROM inventario
WHERE revisiones IS NULL
ORDER BY codigo;
```

**Resultado esperado:** Una fila: `042 | NULL`. Algunas interfaces muestran `NULL` como una celda vacía.

## ¿Cuándo usarlo?

Cuando una ausencia cambia el sentido de una cifra. Un conteo de cero fue registrado; `NULL` no indica un conteo conocido.

## Practica y comprueba

Encuentra el código con cero revisiones. Después comprueba si `WHERE revisiones = NULL` encuentra filas.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** Ejecutado en SQLite; coincidieron el ejemplo y las dos consultas de la práctica. No comprobado en otros motores.

[Documentación de SQLite](https://www.sqlite.org/datatype3.html) · [Libro de consulta SQL](https://goalkicker.com/SQLBook/)

[← Anterior](01-elige-columnas-de-una-tabla.md) · [Siguiente →](03-ordena-y-filtra-resultados.md)
