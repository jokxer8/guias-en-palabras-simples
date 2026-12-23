# 14 · Práctica intermedia: informes multi-tabla

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

La biblioteca necesita conocer cuántos préstamos tiene cada lector, incluyendo a quienes no han pedido libros. Un listado de préstamos no basta: hay dos tablas y cada una responde una pregunta diferente. Vamos a relacionarlas, resumirlas y descubrir cómo un filtro puede ocultar registros sin querer.

### Antes de escribir

Recuerda el capítulo 06: `LEFT JOIN` conserva cada fila de la tabla izquierda incluso sin coincidencias. `AS l` y `AS p` asignan nombres cortos a tablas o columnas; el punto en `l.id` indica de qué tabla procede la columna. `ON l.id = p.lector_id` compara identificadores; el signo `=` compara igualdad. `AND` exige dos condiciones. `COUNT(p.id)` cuenta solo identificadores no nulos, a diferencia de `COUNT(*)`, que contaría incluso una fila de la izquierda sin préstamo. `GROUP BY` reúne por lector; `ORDER BY` fija el orden. `PRIMARY KEY` identifica una fila de forma única. Las comas separan campos y filas, las comillas simples delimitan texto, los paréntesis agrupan definiciones o argumentos y el punto y coma termina cada sentencia. Los tipos `INTEGER` y `TEXT` se enseñaron en el capítulo 08.

![Relaciona lectores → Filtra en ON → Cuenta y contrasta](../assets/14-recorrido.svg)

## ¿Por qué?

Si excluimos a un lector sin préstamo, el informe puede sugerir que no existe.

## ¿Para qué?

Crear un resumen que reconcilie la cantidad total de préstamos abiertos y que muestre ceros reales. No confundas una fila sin coincidencia con una fila de préstamo.

## ¿Cómo?

En una sesión SQLite nueva, crea los datos ficticios y predice qué préstamo coincide con cada lector. Después filtra los abiertos en la relación, no al final del informe.

```sql
CREATE TABLE lectores(id INTEGER PRIMARY KEY, nombre TEXT);
CREATE TABLE prestamos(id INTEGER PRIMARY KEY, lector_id INTEGER, estado TEXT);
INSERT INTO lectores VALUES (1,'Ana'),(2,'Luis'),(3,'Eva');
INSERT INTO prestamos VALUES (11,1,'abierto'),(12,1,'cerrado'),(13,2,'abierto');
SELECT l.id,l.nombre,COUNT(p.id) AS abiertos
FROM lectores AS l
LEFT JOIN prestamos AS p ON l.id=p.lector_id AND p.estado='abierto'
GROUP BY l.id,l.nombre ORDER BY l.id;
SELECT COUNT(*) FROM prestamos WHERE estado='abierto';
```

La primera consulta devuelve Ana/1, Luis/1 y Eva/0; la segunda devuelve 2. La suma de los abiertos por lector coincide con 2. Si Eva desaparece, revisa si moviste el filtro de estado a WHERE: allí se descarta la fila sin coincidencia. Si Eva figura con 1, revisa COUNT(*).

## ¿Cuándo usarlo?

Cuando se muestran clientes sin pedidos, estudiantes sin entregas o lectores sin préstamos.

## Practica y comprueba

Incorpora a Noa (ID 4) y agrega los préstamos 14/1/abierto y 15/4/cerrado. Elabora un informe de préstamos cerrados por lector. Predice las cuatro cantidades, explica por qué Luis y Eva siguen visibles y verifica que la suma coincida con el total cerrado. Haz una segunda consulta de lectores con dos o más préstamos de cualquier estado.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Validación:** Ejecutado en SQLite 3.55.0 en memoria: 5 resultados de ejemplo y práctica comprobados. No se probaron otros motores.

[Documentación oficial](https://www.sqlite.org/lang_select.html) · [Referencia complementaria](https://www.sqlite.org/lang_aggfunc.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/).

[← Anterior](13-practica-facil-lista-prestamos.md) · [Siguiente →](15-practica-avanzada-auditoria-reproducible-de-prestamos.md)
