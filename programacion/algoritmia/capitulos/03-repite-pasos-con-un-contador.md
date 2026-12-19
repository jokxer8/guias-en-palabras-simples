# 03 · Repite pasos con un contador

[Anterior](02-toma-decisiones-y-prueba-los-limites.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](04-encuentra-el-mayor-valor-de-una-lista.md)

Una mesa debe entregar la misma credencial a cada participante. Antes de automatizar, comprueba cuántas veces se ejecuta el paso.

## Antes de seguir

En el capítulo anterior probaste una condición una vez. `MIENTRAS` vuelve a preguntarla antes de cada vuelta. Con una credencial pedida, `0 < 1` permite la primera entrega y `1 < 1` detiene el recorrido. Así puedes explicar por qué no sale una credencial extra.

## ¿Por qué?

Una repetición reemplaza instrucciones copiadas; el contador dice cuántas vueltas ya terminaste.

## ¿Para qué?

Sirve para contar entregas cuando conoces la cantidad solicitada.

## ¿Cómo?

Antes de la primera vuelta, `entregadas` vale 0. Antes de cada nueva vuelta se vuelve a comprobar el límite. El contador aumenta después de entregar, así que siempre representa lo que ya hiciste.

![Recorrido de ejemplo: Cantidad 3; Contador 0 → 1 → 2 → 3; 3 entregas.](../assets/03-recorrido.svg)

Usa papel y lápiz. Las flechas significan «guarda este valor»; cada bloque indentado pertenece a la instrucción anterior.

```text
cantidad ← 3
entregadas ← 0
MIENTRAS entregadas < cantidad:
    Entregar una credencial
    entregadas ← entregadas + 1
MOSTRAR entregadas
```

## ¿Cuándo usarlo?

Úsalo cuando sabes de antemano cuántas veces debes repetir. La cantidad de este ejemplo es un entero no negativo.

## Pruébalo tú

Cambia la cantidad a 0 y a 1. Simula cada vuelta anotando `entregadas` antes y después.

**Comprueba:** Con 0 no hay vueltas; con 1 hay una; con 3 hay tres.

## Un paso más

Con `<=`, cuando ya entregaste 3 de 3 todavía entrarías una vez más.

**Para consultar:** [Diccionario de algoritmos del NIST](https://xlinux.nist.gov/dads/HTML/algorithm.html)
