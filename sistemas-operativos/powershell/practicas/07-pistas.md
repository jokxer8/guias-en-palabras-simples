# 07 · Pistas progresivas

[Capítulo](../capitulos/07-distingue-una-salida-de-un-error.md) · [Rectificación](07-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Existencia

<details>
<summary>Pista 1</summary>

Test-Path consulta presencia; Get-Content lee.

</details>

<details>
<summary>Pista 2</summary>

Una nota de texto y ruta inexistente tienen la misma salida?

</details>

<details>
<summary>Pista 3</summary>

Primero comprueba existencia y luego registra lectura y error.

</details>

<details>
<summary>Pista 4</summary>

Usa Get-Content -LiteralPath ruta -ErrorAction Stop dentro de try; recoge $_ en catch.

</details>

## Intermedia · Vacío

<details>
<summary>Pista 1</summary>

Archivo vacío no implica ruta ausente.

</details>

<details>
<summary>Pista 2</summary>

Test-Path en archivo vacío devuelve qué estado?

</details>

<details>
<summary>Pista 3</summary>

Traza tabla existe, contenido observado, error capturado.

</details>

<details>
<summary>Pista 4</summary>

Prueba ambas rutas individualmente, no reutilices salida de una en otra.

</details>

## Difícil · Tres estados

<details>
<summary>Pista 1</summary>

La observación debe distinguir resultado de diagnóstico.

</details>

<details>
<summary>Pista 2</summary>

n.txt contiene OK, v.txt vacío y x.txt ausente: cómo se clasifican?

</details>

<details>
<summary>Pista 3</summary>

Reserva una fila para cada caso, separa texto y error.

</details>

<details>
<summary>Pista 4</summary>

Ejecuta tres lecturas con Stop/catch, registra contenido o mensaje de error.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Volver al capítulo](../capitulos/07-distingue-una-salida-de-un-error.md)

Repite la lectura ausente con mensajes detallados, sin cambiar el estado capturado.

**Pista:** Agrega `-Verbose` a la llamada y conserva el resultado en una variable.

[Rectifica tu solución](./07-rectifica-tu-solucion.md)

</details>
