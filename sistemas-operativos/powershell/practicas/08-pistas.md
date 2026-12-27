# 08 · Pistas progresivas

[Capítulo](../capitulos/08-lee-respuestas-json-de-prueba.md) · [Rectificación](08-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Estado

<details>
<summary>Pista 1</summary>

false sin comillas es booleano JSON.

</details>

<details>
<summary>Pista 2</summary>

Arte es texto y abierta qué tipo?

</details>

<details>
<summary>Pista 3</summary>

Registra las dos propiedades y llama GetType en abierta.

</details>

<details>
<summary>Pista 4</summary>

Pasa el JSON literal al conversor, consulta .sala y .abierta.

</details>

## Intermedia · Cambio

<details>
<summary>Pista 1</summary>

El número 2 sigue siendo número al modificar el booleano.

</details>

<details>
<summary>Pista 2</summary>

Qué propiedad cambia y cuál no?

</details>

<details>
<summary>Pista 3</summary>

Usa dos textos con libros=2 y disponibilidad true/false.

</details>

<details>
<summary>Pista 4</summary>

Convierte ambos; compara libros y tipo de disponibilidad.

</details>

## Difícil · Sintaxis

<details>
<summary>Pista 1</summary>

Un booleano entre comillas pasa a texto; falta de coma invalida sintaxis.

</details>

<details>
<summary>Pista 2</summary>

Prueba {"ok":false}, {"ok":"false"}, {"ok":false "n":1}.

</details>

<details>
<summary>Pista 3</summary>

Prepara tabla conversión, propiedad/tipo, error; procesa por separado.

</details>

<details>
<summary>Pista 4</summary>

ConvertFrom-Json con Stop/catch; no interpretes excepción como respuesta HTTP.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[← Capítulo](../capitulos/08-lee-respuestas-json-de-prueba.md)

Para una disponibilidad negativa usa `false`; una cantidad se escribe como número sin comillas. No necesitas hacer la solicitud local.

[Rectifica tu solución](08-rectifica-tu-solucion.md) después de intentarlo.

</details>
