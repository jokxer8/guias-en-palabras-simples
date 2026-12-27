# Pistas · 08 · Calcula el estado con un disparador

[Regresa al enunciado](../capitulos/08-calcula-el-estado-con-un-disparador.md) · [Rectifica después del intento](08-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

BEFORE modifica NEW

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué estado corresponde a plazas cero?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Inserta 3 y4 sin estado, observa etiquetas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`INSERT INTO estaciones(id,plazas) VALUES(3,___),(4,___)`: recupera los valores de las fichas, omite el estado y comprueba sus etiquetas.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

UPDATE dispara también

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué fila se vuelve llena?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Cambia id3 a cero y compara id4 sin alterar

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): UPDATE estaciones SET plazas=0 WHERE id=___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

ROLLBACK restaura etiqueta y valor

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué cambia si 4 pasa a 1?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee durante transacción, revierte, comprueba si función valida negativos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): BEGIN; UPDATE ... WHERE id=4; ROLLBACK

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Enunciado](../capitulos/08-calcula-el-estado-con-un-disparador.md)

Da a la nueva estación un ID que no se repita. Para cambiar una sola fila señala su ID con WHERE. No incluyas estado entre los datos que escribes.

</details>
