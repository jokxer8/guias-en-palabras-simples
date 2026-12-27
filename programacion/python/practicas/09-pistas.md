# Pistas progresivas · Capítulo 09

[← Capítulo](../capitulos/09-entiende-los-errores-y-valida-entradas.md)

Abre una pista a la vez y vuelve a intentarlo antes de pasar a la siguiente. Registra la ayuda utilizada.

## Fácil · Recibe una cantidad

<details>
<summary>Pista 1</summary>

`int` puede fallar.

</details>

<details>
<summary>Pista 2</summary>

¿Qué prueba comprueba el límite?

</details>

<details>
<summary>Pista 3</summary>

Convierte primero; decide después.

</details>

<details>
<summary>Pista 4</summary>

Encierra la conversión en `try` y trata `ValueError` aparte.

</details>

## Intermedia · Recupera un pedido

<details>
<summary>Pista 1</summary>

Leer y convertir pueden fallar por causas distintas.

</details>

<details>
<summary>Pista 2</summary>

¿Cuándo podrás multiplicar?

</details>

<details>
<summary>Pista 3</summary>

Encadena lectura, conversión y regla; captura dos errores específicos.

</details>

<details>
<summary>Pista 4</summary>

Usa `except FileNotFoundError` y `except ValueError` después de `try`.

</details>

## Difícil · Diagnostica una regla

<details>
<summary>Pista 1</summary>

Una regla puede exigir dos límites a la vez.

</details>

<details>
<summary>Pista 2</summary>

¿Cuál condición debe cumplirse para aceptar?

</details>

<details>
<summary>Pista 3</summary>

Primero intenta convertir; después aplica la regla. El resultado lógico representa aceptación.

</details>

<details>
<summary>Pista 4</summary>

Usa dos comparaciones unidas por `and`, o dos decisiones anidadas; trata la excepción de conversión.

</details>

[Rectifica tu solución](09-rectifica-tu-solucion.md)
