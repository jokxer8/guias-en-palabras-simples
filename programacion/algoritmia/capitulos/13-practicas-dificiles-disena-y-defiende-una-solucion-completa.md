# 13 · Prácticas difíciles: diseña y defiende una solución completa

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## ¿Por qué?
La tienda necesita un listado por hora y poder consultar un pedido por su código. Si dos pedidos tienen la misma hora, conserva el orden en que llegaron.

## ¿Para qué?
Ordena por hora sin perder empates. Construye un índice por código y rechaza códigos duplicados antes de usarlo. Haz pruebas con lista vacía, empate y código ausente.

## ¿Cómo?

![Recorrido: Ordenar por hora, Consultar por código, Comprobar empates](../assets/13-recorrido.svg)

### Pedidos con hora repetida

Llegan P3 a las 09:00, P1 a las 08:30 y P2 a las 09:00. El orden debe ser P1, P3, P2. Consultar P2 devuelve sus datos; X no existe.

Antes de programar, escribe las entradas y el resultado que esperas. Después ejecuta la solución con datos de prueba. Cambia una entrada y anticipa qué debe ocurrir sin alterar el caso original.

## ¿Cuándo usarlo?
El ordenamiento cuesta O(n log n) y el índice ocupa O(n) memoria adicional. Sirve cuando vas a repetir consultas por código; para una consulta ocasional, recorrer la lista puede bastar.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/13-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/13-rectifica-tu-solucion.md)

[Referencia oficial](https://docs.python.org/3/howto/sorting.html)

[Anterior](12-practicas-intermedias-combina-busqueda-orden-y-pruebas.md) · [Volver a Programación](../../README.md)
