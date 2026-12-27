# Pistas · 15 · Práctica avanzada: auditoría reproducible de préstamos

[Regresa al enunciado](../capitulos/15-practica-avanzada-auditoria-reproducible-de-prestamos.md) · [Rectifica después del intento](15-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

HAVING filtra grupos duplicados

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué códigos se repiten?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Cuenta códigos y selecciona apariciones mayores de una

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): GROUP BY codigo HAVING COUNT(*) ___ 1

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Referencia huérfana no tiene lector

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué lectores existen y qué IDs no?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Busca eventos sin pareja y cuenta por estado

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE NOT EXISTS(SELECT 1 FROM lectores l WHERE l.id=e.___)

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Revertir conserva origen

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué fila tiene lector8?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee antes, cambia solo fila6, verifica y revierte

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): BEGIN; UPDATE eventos SET lector_id=___ WHERE fila=6; ROLLBACK

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo](../capitulos/15-practica-avanzada-auditoria-reproducible-de-prestamos.md)

La vista ya registra los duplicados con una condición por grupo. La condición NOT EXISTS se vuelve verdadera para lectores 9 y 8. Un recuento de grupos no equivale a número de filas. La reversión solo protege el cambio hecho dentro de BEGIN.

Escribe primero tu predicción, intenta resolverlo y compara por separado cada resultado.

</details>
