# 11 · Pistas graduales

[← Capítulo](../capitulos/11-errores-y-depuracion.md) · [Rectifica tu solución](11-rectifica-tu-solucion.md)

Intenta primero sin ayuda y registra cada pista abierta.

## Fácil

<details>
<summary>Pista 1</summary>

No toda cadena representa un entero.

</details>

<details>
<summary>Pista 2</summary>

Qué prueba excede el rango?

</details>

<details>
<summary>Pista 3</summary>

Distingue multiplicación de conversión.

</details>

<details>
<summary>Pista 4</summary>

Integer.Parse(texto) dentro de Try; después ...

</details>

## Intermedia

<details>
<summary>Pista 1</summary>

Formato y regla son independientes.

</details>

<details>
<summary>Pista 2</summary>

Qué valor es numérico pero no admisible?

</details>

<details>
<summary>Pista 3</summary>

Comprueba cantidad solo después de Parse.

</details>

<details>
<summary>Pista 4</summary>

If cantidad ... Then; usa una rama para informar rechazo.

</details>

## Difícil

<details>
<summary>Pista 1</summary>

Fin no significa éxito.

</details>

<details>
<summary>Pista 2</summary>

En qué casos el total no tiene significado?

</details>

<details>
<summary>Pista 3</summary>

Compara formato, límite y caso interior; registra línea previa a Parse.

</details>

<details>
<summary>Pista 4</summary>

Catch ex As FormatException: muestra aviso; reserva el cálculo para ...

</details>

