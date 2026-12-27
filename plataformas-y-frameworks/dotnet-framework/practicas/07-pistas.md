# 07 · Pistas progresivas

[Capítulo](../capitulos/07-gestiona-ajustes-expresiones-regulares-y-cache.md) · [Rectificación](07-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Patrón

<details>
<summary>Pista 1</summary>

Anclas regex restringen toda la cadena.

</details>

<details>
<summary>Pista 2</summary>

AB, A, ab: cuáles tienen dos mayúsculas ASCII?

</details>

<details>
<summary>Pista 3</summary>

Separa longitud y conjunto permitido.

</details>

<details>
<summary>Pista 4</summary>

Patrón \A[A-Z]{2}\z; evalúa cada cadena.

</details>

## Intermedia · Letra y cuatro dígitos

<details>
<summary>Pista 1</summary>

Las llaves indican número de repeticiones.

</details>

<details>
<summary>Pista 2</summary>

C1234 tiene una letra y cuatro dígitos; C C1234 no.

</details>

<details>
<summary>Pista 3</summary>

Registra cadena, IsMatch, caché antes/después de Remove.

</details>

<details>
<summary>Pista 4</summary>

En copia App.config usa \A[A-Z][0-9]{4}\z; agrega solo válidos.

</details>

## Difícil · Tres dígitos

<details>
<summary>Pista 1</summary>

El patrón no garantiza que la clave haya sido guardada.

</details>

<details>
<summary>Pista 2</summary>

123,12,A12: qué pasa en cada caso?

</details>

<details>
<summary>Pista 3</summary>

Registra tres resultados y existencia de clave antes/tras retirar.

</details>

<details>
<summary>Pista 4</summary>

\A[0-9]{3}\z; agrega 123; consulta y retira; consulta otra vez.

</details>
