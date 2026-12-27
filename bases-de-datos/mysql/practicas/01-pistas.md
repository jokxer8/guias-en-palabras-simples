# Pistas · 01 · Identifica tu servidor y la base seleccionada

[Regresa al enunciado](../capitulos/01-identifica-tu-servidor-y-tu-base.md) · [Rectifica después del intento](01-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

VERSION() lee versión, no identifica un servidor único

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cómo saber si A tiene base elegida?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Pregunta ambos datos por separado sin USE

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT VERSION(), ___();

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

DATABASE() lee contexto

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál columna debe variar entre A y B?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara fichas misma versión, bases distintas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Tabla: base A ___ / base B ___ / versión A ___ / versión B ___. Decide qué cambia y qué no debería cambiar.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Una base con nombre conocido en un servidor no autorizado tampoco se toca

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

La versión y el nombre coinciden, pero qué dato de conexión no coincide?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Contrasta servidor/perfil autorizado, versión y base; detente si el perfil no coincide

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): Ficha: conexión esperada / conexión observada / base / decisión ___

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Anota qué esperas que cambie y qué debe quedar igual.
2. Cambia una cosa a la vez. Comprueba el contexto en la misma sesión en la que hiciste USE.

</details>
