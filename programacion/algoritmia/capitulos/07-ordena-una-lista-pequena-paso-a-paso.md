# 07 · Ordena una lista pequeña paso a paso

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-busca-un-elemento-y-explica-si-no-aparece.md) · [Siguiente →](08-prueba-la-busqueda-binaria-con-datos-ordenados.md)

Tienes tres fichas: 7, 3 y 5. Ordénalas sin perder ninguna y dejando claro qué hiciste en cada paso.

## Antes de seguir

`datos[i]` significa «la ficha en la posición `i`», contando desde cero. La primera ficha ya forma un tramo ordenado por sí sola. `i` elige la siguiente ficha; `j` sigue el hueco mientras desplazas valores. Antes de leer el recorrido, señala dónde quedará 3 después de mover 7.

## ¿Por qué?

Para ordenar sin adivinar, mantén ordenada solo la parte que ya revisaste. El resto puede seguir como llegó.

## ¿Para qué?

El ordenamiento por inserción coloca cada número en el lugar que le corresponde dentro del tramo ya ordenado.

## ¿Cómo?

Aparta el número actual. Desplaza una posición a la derecha los números anteriores que sean mayores. Coloca el número apartado en el hueco que queda. Con 7, 3 y 5, primero insertas 3 antes de 7; después insertas 5 entre ambos.

![7 · 3 · 5 → 3 · 7  |  5 → 3 · 5 · 7](../assets/07-recorrido.svg)

```pseudocode
datos ← [7, 3, 5]
PARA i DESDE 1 HASTA longitud(datos) - 1:
    actual ← datos[i]
    j ← i
    MIENTRAS j > 0:
        SI datos[j - 1] ≤ actual:
            SALIR DEL MIENTRAS
        datos[j] ← datos[j - 1]
        j ← j - 1
    datos[j] ← actual
MOSTRAR datos
```

## ¿Cuándo usarlo?

Usa este método para aprender con listas pequeñas o casi ordenadas. En una aplicación con listas grandes, empieza por la función de ordenamiento del lenguaje salvo que tengas una razón para implementar otra.

## Práctica: comprueba el resultado

Haz el recorrido en papel con [4, 2, 4, 1]. Marca qué parte está ordenada después de cada vuelta y comprueba qué pasa con una ficha repetida.

<details>
<summary>Comprueba tu resultado</summary>

Después de insertar 2: [2, 4, 4, 1]. Después de insertar el segundo 4: [2, 4, 4, 1]. Después de insertar 1: [1, 2, 4, 4]. Los dos 4 se conservan.

</details>

## Un paso más

La clave es no desplazar valores iguales. Si dos fichas de 4 llevan nombres distintos, seguirán en su orden original.

**Fuente de consulta:** [NIST: ordenamiento por inserción](https://xlinux.nist.gov/dads/HTML/insertionSort.html).
