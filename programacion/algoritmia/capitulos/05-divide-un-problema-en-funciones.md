# 05 · Divide un problema en funciones

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-encuentra-el-mayor-valor-de-una-lista.md) · [Siguiente](06-busca-un-elemento-y-explica-si-no-aparece.md)

En una feria, el precio de una impresión es el mismo para todos, pero cada pedido tiene una cantidad distinta.

## Antes de seguir

Escribe primero la regla en palabras: «cantidad de impresiones por precio de una impresión». En `costoImpresion(3, 5)`, el primer dato toma el lugar de `cantidad` y el segundo el de `precioPorUnidad`. La función devuelve 15; solo `MOSTRAR`, que ya usaste antes, hace visible ese número.

## ¿Por qué?

Si escribes la regla en varios lugares, es fácil corregir uno y olvidar otro.

## ¿Para qué?

Una función reúne una tarea pequeña que puedes usar y comprobar por separado.

## ¿Cómo?

Dale un nombre que diga qué calcula. Sus parámetros son los datos que recibe. «DEVOLVER» entrega el resultado al paso que la llamó; no equivale a mostrarlo.

![Ejemplo: 3 impresiones × 5; costoImpresion(3, 5); Devuelve 15.](../assets/05-recorrido.svg)

Puedes hacer la prueba a mano. Sustituye los datos en cada llamada y anota qué devuelve.

```text
FUNCIÓN costoImpresion(cantidad, precioPorUnidad):
    DEVOLVER cantidad × precioPorUnidad

pedidoA ← costoImpresion(3, 5)
pedidoB ← costoImpresion(0, 5)
MOSTRAR pedidoA, pedidoB
```

## ¿Cuándo usarlo?

Úsala cuando puedas describir una tarea con una entrada y una salida: calcular un importe o comprobar una regla.

## Práctica: comprueba qué cambió

Calcula un pedido de 7 impresiones a 4. Luego prueba 0 impresiones a 4.

<details>
<summary>Comprueba tu resultado</summary>

Los resultados son 28 y 0. La misma regla también produce 15 para el pedido de 3 a 5.

</details>

## Un paso más

Decide por separado qué hacer con cantidades negativas. Aquí las entradas son enteros no negativos; la regla de validación no está implementada.

**Fuente de consulta:** [Diccionario de algoritmos del NIST](https://xlinux.nist.gov/dads/HTML/algorithm.html).
