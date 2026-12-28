# Pistas · 10 · Procedimientos y funciones

[Regresa al enunciado](../capitulos/10-procedimientos-y-funciones.md) · [Rectifica después del intento](10-rectifica-tu-solucion.md)

Abre una pista a la vez. Los huecos ___ no son código listo para ejecutar.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

RETURN entrega una expresión al punto de llamada.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué costo obtiene la función para 1 antes de añadir 2?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Separa cálculo dentro de rutina, suma fuera y salida.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`FUNCTION costo(c IN NUMBER) RETURN NUMBER IS BEGIN RETURN ___; END costo;`: decide la expresión y después cómo usarla.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

La rama con RETURN termina la función antes de la siguiente.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Cuándo debe añadirse exactamente el cargo?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Contrasta una cantidad inferior, igual y superior; no repitas fórmula dentro de mostrar.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Dentro de precio: `IF p ___ 4 THEN RETURN ___; END IF; RETURN ___;`; define luego una rutina de acción.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

La regla inclusiva debe valer para un costo interior superior, no solo igual.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Dónde se añade transporte y dónde se resta subvención?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Comprueba que la primera y última llamada al mismo costo dan igual; separa cálculo, transporte y mensaje.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`FUNCTION pago(c IN NUMBER) RETURN NUMBER IS ... IF c ___ 40 THEN RETURN ___; END IF; ...`; completa según el contrato.

</details>

