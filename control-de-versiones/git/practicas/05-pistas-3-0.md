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

En la rama que recibe, completa `git merge --… …`; elige la opción que no crea una combinación si no puede avanzar directamente. Comprueba el archivo.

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

Selecciona la rama de destino; completa `git … --ff-only …` con la operación y su origen. El historial debe contener la referencia que integraste.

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

Completa la operación que solo permite avanzar la rama si el historial lo autoriza; si falla conserva el estado y examina las referencias antes de decidir.

</details>
