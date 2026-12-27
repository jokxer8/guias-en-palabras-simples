# Pistas · 04 · Diseña una tabla y comprueba cómo cambia

[Regresa al enunciado](../capitulos/04-disena-y-modifica-una-tabla.md) · [Rectifica después del intento](04-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

DEFAULT aplica a campo omitido

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Sala A indica estado?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Crea tabla con regla estado e IDs únicos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): estado ENUM(...) NOT NULL DEFAULT 'solicitado'

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

ADD COLUMN incorpora columna

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué cupo reciben las dos filas antiguas?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Añade cupos e inspecciona ambas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ALTER TABLE reservas_lab ADD COLUMN cupos INT NOT NULL DEFAULT ___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Nota opcional admite NULL

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué diferencia hay entre cupo1 y nota ausente?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Añade nota y tercera fila con dato de cupos, inspecciona anteriores

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`ALTER TABLE reservas_lab ADD COLUMN nota VARCHAR(60) ___`: decide si admite ausencia y verifica qué sucede al omitir el valor en una nueva fila; no intentes revertir DDL.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Agrega una nota opcional de hasta 60 caracteres y comprueba la fila antigua.

**Pista:** Declara la columna como nullable, no le asignes texto por defecto.

</details>
