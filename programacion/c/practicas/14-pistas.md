# 14 · Pistas de las prácticas independientes

[Capítulo](../capitulos/14-practicas-dificiles-construye-y-comprueba-un-inventario.md) · [Rectificación](14-rectifica-tu-solucion.md)

Abre una pista cada vez; registra cuántas necesitas.

## Fácil

<details>
<summary>Pista 1</summary>

Los cambios se hacen en copia

</details>

<details>
<summary>Pista 2</summary>

¿qué valores debe conservar el original?

</details>

<details>
<summary>Pista 3</summary>

copia y prueba cada movimiento

</details>

<details>
<summary>Pista 4</summary>

actualiza temporal.

</details>

## Intermedia

<details>
<summary>Pista 1</summary>

Un paso inválido rechaza todo

</details>

<details>
<summary>Pista 2</summary>

¿qué sucede al segundo?

</details>

<details>
<summary>Pista 3</summary>

verifica antes de publicar

</details>

<details>
<summary>Pista 4</summary>

corta sin escribir candidato.

</details>

## Difícil

<details>
<summary>Pista 1</summary>

Aunque memoria sea correcta, archivo puede fallar

</details>

<details>
<summary>Pista 2</summary>

¿qué modo evita sustituir?

</details>

<details>
<summary>Pista 3</summary>

separa validación, escritura y lectura

</details>

<details>
<summary>Pista 4</summary>

fopen(...,"wx").

</details>

## Ayuda del ejercicio anterior (archivo conservado)

# Pistas · Movimientos de inventario

[Volver al enunciado](../capitulos/14-practicas-dificiles-construye-y-comprueba-un-inventario.md)

1. Dibuja el estado de entrada y la salida en dos columnas.
2. Valida el ID y la cantidad antes de modificar el candidato. Cierra el archivo y verifica errores antes de considerar válido el guardado.
3. Prueba primero el caso esperado y luego uno que deba rechazarse. Un rechazo correcto no cambia la entrada.
