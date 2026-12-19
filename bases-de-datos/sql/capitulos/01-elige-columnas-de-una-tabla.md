# 01 · Elige columnas de una tabla

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Elegir qué mostrar, sin borrar el resto

Imagina que preparas un cartel para el mostrador: cada libro necesita el título y si se presta, no el código interno. Las tres partes de la consulta son `SELECT` (qué columnas mostrar), `FROM` (en qué tabla buscarlas) y `ORDER BY` (cómo ordenar). La tabla sigue guardando todos sus datos.

## ¿Por qué?

Una biblioteca necesita mostrar el título y si se puede prestar, sin mostrar sus códigos internos.

## ¿Para qué?

Entender que una fila representa un libro y que elegir columnas no elimina filas ni modifica los datos.

## ¿Cómo?

![Tabla → columnas elegidas → lista ordenada](../assets/01-recorrido.svg)

El código de preparación crea una tabla temporal. Ejecútalo una vez en una sesión de práctica. La última consulta es la que contesta la pregunta: `SELECT` elige columnas, `FROM` indica la tabla y `ORDER BY` fija el orden de salida. Aquí puedes ordenar por el código sin mostrarlo.

**Antes de ejecutar:** Lee primero la última línea: muestra `titulo` y `disponible`, pero ordena por `id`. Con los IDs 3, 1 y 2 de la preparación, señala en el papel qué libro saldrá primero y qué dos datos verás de él. `CREATE TEMPORARY TABLE` prepara un espacio para la sesión; `INSERT` carga los tres libros ficticios.

```sql
CREATE TEMPORARY TABLE libros (
  id INTEGER PRIMARY KEY, titulo VARCHAR(60), disponible VARCHAR(2)
);
INSERT INTO libros (id, titulo, disponible) VALUES
  (3, 'Mapa de lluvia', 'No'),
  (1, 'Aves del barrio', 'Sí'),
  (2, 'El río cercano', 'Sí');
SELECT titulo, disponible FROM libros ORDER BY id;
```

**Resultado esperado:** En orden: Aves del barrio/Sí, El río cercano/Sí, Mapa de lluvia/No.

## ¿Cuándo usarlo?

Cuando necesitas un listado con lo necesario, sin pedir todas las columnas. Más adelante aprenderás a elegir filas con WHERE.

### Practica y comprueba

Invierte el orden de las columnas en SELECT y luego usa ORDER BY id DESC. Comprueba por separado qué cambia.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** Ejecutado en SQLite 3.55.0: se comprobaron las filas y ambos órdenes.

[Referencia oficial](https://www.sqlite.org/lang_select.html) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente:** [02 · Nombra columnas y entiende los tipos y NULL](02-nombra-columnas-tipos-y-null.md).
