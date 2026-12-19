# 04 · Recorre una lista y encuentra su mayor valor

[Anterior](03-repite-pasos-con-un-contador.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](05-divide-un-problema-en-funciones.md)

Tienes una lista de cambios de saldo y quieres saber cuál fue el mayor. Si todos son negativos, empezar en cero te daría un resultado que nunca apareció.

## Antes de seguir

En el capítulo anterior, el contador guardaba cuántas entregas llevabas. Ahora `mayor` guarda otro dato que cambia durante el recorrido: el mejor valor visto. Si las dos primeras cifras son −8 y −3, −3 gana porque está más cerca de cero. La comparación debe elegir entre datos reales, no empezar inventando un cero.

## ¿Por qué?

Guardar el mayor visto evita ordenar toda la lista solo para responder una pregunta.

## ¿Para qué?

Sirve para obtener el máximo de datos comparables con un solo recorrido.

## ¿Cómo?

El primer valor es la referencia inicial. Cada vez que lees otro, lo sustituyes solo si el nuevo dato es mayor. En una lista vacía fallaría intentar leer el primero; por eso se comprueba antes.

![Recorrido de ejemplo: −8, −3, −5; Mayor −8 → −3 → −3; Resultado −3.](../assets/04-recorrido.svg)

Usa papel y lápiz. Las flechas significan «guarda este valor»; cada bloque indentado pertenece a la instrucción anterior.

```text
lista ← [-8, -3, -5]
SI la lista está vacía:
    MOSTRAR "Sin datos"
SI NO:
    mayor ← primer elemento
    PARA cada dato después del primero:
        SI dato > mayor:
            mayor ← dato
    MOSTRAR mayor
```

## ¿Cuándo usarlo?

Úsalo cuando necesitas el valor más alto, no el orden completo. Acuerda qué devolver si no hay datos.

## Pruébalo tú

Simula `[-8, -3, -5]`, `[4, 4]`, `[7]` y `[]`. Anota cuándo cambia `mayor`.

**Comprueba:** Los resultados son `-3`, `4`, `7` y `Sin datos`.

## Un paso más

Con `n` entradas no vacías haces `n − 1` comparaciones. Si buscas también la primera posición del máximo, conserva su índice y no cambies ante un empate.

**Para consultar:** [Diccionario de algoritmos del NIST](https://xlinux.nist.gov/dads/HTML/algorithm.html)
