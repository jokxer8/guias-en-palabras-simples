# Pistas por reto · C# 03

[Volver al capítulo](../capitulos/03-toma-decisiones-y-valida-texto-con-tryparse.md) · [Rectificación](./03-rectifica-tu-solucion.md)

Abre una pista cada vez. Intenta el ejercicio de nuevo antes de abrir la siguiente.

## Fácil

<details><summary>Pista 1</summary>

TryParse separa conversión del contenido numérico.

</details>

<details><summary>Pista 2</summary>

Qué resultado lógico esperas al convertir x?

</details>

<details><summary>Pista 3</summary>

Haz una tabla con columnas texto, conversión y signo.

</details>

<details><summary>Pista 4</summary>

Si TryParse devuelve true, comprueba el signo; si falla, no uses el valor out.

</details>

## Intermedio

<details><summary>Pista 1</summary>

El límite de cinco incluye el propio cinco.

</details>

<details><summary>Pista 2</summary>

Seis se convierte correctamente? En qué etapa se rechaza?

</details>

<details><summary>Pista 3</summary>

Separa texto no convertible, inferior al mínimo, superior al máximo y admitido.

</details>

<details><summary>Pista 4</summary>

if (!int.TryParse(…, out int n)) … else if (n < 0 || n > …) …

</details>

## Difícil

<details><summary>Pista 1</summary>

No confundas un 0 real con el valor que puede quedar tras una conversión fallida.

</details>

<details><summary>Pista 2</summary>

Por qué el texto vacío y el 0 incumplen requisitos diferentes?

</details>

<details><summary>Pista 3</summary>

Prueba los seis textos en orden y escribe primero una columna de conversión.

</details>

<details><summary>Pista 4</summary>

Conserva el orden if/else if/else; para el intervalo comprueba n < 1 o n > … solo tras una conversión válida.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Volver al capítulo](../capitulos/03-toma-decisiones-y-valida-texto-con-tryparse.md)

</details>
