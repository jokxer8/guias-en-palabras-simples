# 08 · Prueba la búsqueda binaria con datos ordenados

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-ordena-una-lista-pequena-paso-a-paso.md) · [Siguiente →](09-cuenta-operaciones.md)

Si una lista ya está ordenada, no necesitas leer todos sus números para encontrar uno.

## Antes de seguir

`izquierda` y `derecha` marcan las posiciones que todavía pueden contener el dato; las dos se incluyen. `piso` se queda con el entero inferior si la división del centro da decimal. Si el valor del centro es demasiado pequeño, ya sabes que tampoco sirve ninguno a su izquierda: marca qué posiciones conservarías.

## ¿Por qué?

Al mirar el centro puedes descartar media lista. Eso solo es seguro cuando los valores siguen un orden.

## ¿Para qué?

La búsqueda binaria devuelve un índice válido o indica que no encontró el valor. En este ejemplo los índices empiezan en cero y −1 significa «no encontrado».

## ¿Cómo?

Empieza con izquierda = 0 y derecha = último índice. Si el centro es menor que el objetivo, busca a la derecha; si es mayor, busca a la izquierda. Para 18 en [4, 9, 12, 18, 25], comparas primero con 12 y luego con 18.

![4 · 9 · 12 · 18 · 25 → 18 > 12: ve a la derecha → 18 en el índice 3](../assets/08-recorrido.svg)

```pseudocode
FUNCIÓN buscar(datos, objetivo):
    izquierda ← 0
    derecha ← longitud(datos) - 1
    MIENTRAS izquierda ≤ derecha:
        centro ← izquierda + piso((derecha - izquierda) / 2)
        SI datos[centro] = objetivo: DEVOLVER centro
        SI datos[centro] < objetivo:
            izquierda ← centro + 1
        SI NO:
            derecha ← centro - 1
    DEVOLVER -1
```

## ¿Cuándo usarlo?

Úsala si los datos ya están ordenados o piensas hacer muchas búsquedas sobre ellos. Si están desordenados y solo buscas una vez, una búsqueda lineal puede ser la opción más sencilla.

## Práctica: comprueba el resultado

Busca 18 y 17 en [4, 9, 12, 18, 25]. Repite con una lista vacía y con [4] buscando 4.

<details>
<summary>Comprueba tu resultado</summary>

18 devuelve 3. Para 17 comparas 12 y 18, se cruzan los límites y obtienes −1. La lista vacía también devuelve −1; [4] devuelve 0.

</details>

## Un paso más

Con repetidos, el índice encontrado puede no ser el primero. No uses este ejemplo para buscar la primera aparición sin adaptarlo.

**Fuente de consulta:** [NIST: búsqueda binaria](https://xlinux.nist.gov/dads/HTML/binarySearch.html).
