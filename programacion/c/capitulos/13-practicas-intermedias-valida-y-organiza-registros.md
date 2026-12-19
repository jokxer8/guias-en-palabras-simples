# 13 · Prácticas intermedias: valida y organiza registros

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de seguir

Un texto como `9x` empieza con un número, pero no representa un entero completo para esta regla. Separa conversión, revisión del rango y ordenación: ningún resultado rechazado debe llegar a la lista que ordenas. Antes de programar, diseña un dato que falle en cada uno de los dos primeros pasos.

## ¿Por qué?
El taller recibe unidades en texto. Un valor con letras, negativo o fuera del intervalo no debe mezclarse con el inventario válido.

## ¿Para qué?
Convierte cantidades entre 0 y 1000. Cuenta los rechazados y ordena las cantidades válidas de menor a mayor. No supongas que todas las filas son válidas.

## ¿Cómo?

![Recorrido: Leer cantidad, Validar rango, Ordenar válidos](../assets/13-recorrido.svg)

### Registros de un taller

Con 12, -4, 9x, 2 y 0 deben quedar 0, 2 y 12; hay dos rechazos.

Antes de programar, escribe las entradas y el resultado que esperas. Después ejecuta la solución con datos de prueba. Cambia una entrada y anticipa qué debe ocurrir sin alterar el caso original.

## ¿Cuándo usarlo?
Esta solución trabaja con un lote en memoria; en un archivo real, primero elimina el salto de línea de cada registro y añade el número de fila a cada rechazo.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/13-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/13-rectifica-tu-solucion.md)

[Anterior](12-practicas-faciles-calcula-decide-y-repite.md) · [Siguiente](14-practicas-dificiles-construye-y-comprueba-un-inventario.md)
