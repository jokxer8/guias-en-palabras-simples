# Pistas · Capítulo 05

[Volver al capítulo](../capitulos/05-integra-una-rama-y-comprueba-que-llego.md)

Intenta cada reto antes de abrir su primera pista. Si necesitas más, abre una a la vez y anota la ayuda utilizada.

## Fácil · reconoce

<details>
<summary>Pista 1 · Regla</summary>

Antes de fusionar debes situarte en la rama que recibirá el cambio.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Cuál rama necesita Hora 9?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Consulta nombre de rama y verifica origen antes de integrar.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git switch base; git merge --ff-only ensayo; comprobar archivo...

</details>

## Intermedia · transfiere

<details>
<summary>Pista 1 · Regla</summary>

Un avance directo desplaza base a la punta de ensayo.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Los dos commits de ensayo son descendientes de la base intacta?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Compara log antes y después y busca ambos mensajes.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git switch base; git merge --ff-only ensayo; git log --oneline

</details>

## Difícil · decide

<details>
<summary>Pista 1 · Regla</summary>

ff-only exige que base sea ancestro de la otra rama.

</details>

<details>
<summary>Pista 2 · Pregunta</summary>

Base y ensayo avanzaron por separado?

</details>

<details>
<summary>Pista 3 · Organización</summary>

Dibuja un ancestro con dos hijos; consulta cada identificador sin modificarlo.

</details>

<details>
<summary>Pista 4 · Estructura parcial</summary>

git merge --ff-only ensayo; si falla: observar estado e historial...

</details>
