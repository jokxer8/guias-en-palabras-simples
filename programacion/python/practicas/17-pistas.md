# 17 · Pistas por reto

[← Volver a las prácticas](../capitulos/17-practicas-intermedias.md)

Abre una pista por vez y vuelve a intentar la actividad antes de abrir la siguiente. Registra el nivel de ayuda.

## Reto 1

<details><summary>Pista 1 · Recuerda</summary>

La función recibe textos y devuelve total de minutos positivos y cantidad de inválidos; int puede fallar.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué pasa si una vuelta contiene texto no convertible?

</details>

<details><summary>Pista 3 · Organiza</summary>

Sigue los acumuladores con 20 y 15 antes de llegar a tres, -5 y 0; verifica qué datos cuentan como rechazo.

</details>

<details><summary>Pista 4 · Estructura</summary>

Inicializa ambos contadores antes de recorrer la lista. Convierte cada texto dentro del ciclo. Si no se convierte, cuenta el error y pasa a la siguiente vuelta. Si es cero o negativo, cuenta el rechazo; en otro caso, suma. Devuelve al terminar.

</details>


## Reto 2

<details><summary>Pista 1 · Recuerda</summary>

strip quita los espacios extremos; lower unifica mayúsculas y minúsculas; no cambies la lista original.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Cuándo dos categorías representan la misma clave?

</details>

<details><summary>Pista 3 · Organiza</summary>

Transforma Papel, papel y TINTA en una variable nueva por vuelta; antes de aumentar, pregunta si la clave normalizada ya existe.

</details>

<details><summary>Pista 4 · Estructura</summary>

Guarda la versión limpia de cada categoría en otra variable, no en la lista original. Si la categoría limpia no está vacía, busca su contador actual con `get` y aumenta uno. Si está vacía, aumenta únicamente el contador de vacíos.

</details>


## Reto 3

<details><summary>Pista 1 · Recuerda</summary>

Cada línea de pedidos.txt es texto; una lectura que falla no tiene un total confiable.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué diferencia hay entre archivo vacío y archivo ausente?

</details>

<details><summary>Pista 3 · Organiza</summary>

Separa archivo con 3, cinco, 2, 0 de archivo vacío y ausente; prepara los tres contadores en la función de revisión.

</details>

<details><summary>Pista 4 · Estructura</summary>

Separa la operación de lectura de la regla que revisa una línea. La regla puede recorrer el archivo igual que una lista. Devuelve tres contadores cuando termina. Captura errores de archivo alrededor de la lectura y usa `else:` de `try` para mostrar resultados solo si la lectura terminó sin error.

</details>


[Rectifica tu solución](17-rectifica-tu-solucion.md)
