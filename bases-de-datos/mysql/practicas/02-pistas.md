# 02 · Pistas

[Volver al capítulo](../capitulos/02-elige-tipos-para-precios-texto-y-datos-ausentes.md)

Distingue el precio desconocido del cero. En el SELECT pide solo la columna nombre.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

DECIMAL(7,2) admite siete dígitos totales y dos decimales; DATETIME(3) conserva milisegundos, VARCHAR admite texto variable y NULL significa ausencia.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué distingue el agua de cortesía del café sin precio? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista los precios ausentes sin confundirlos con cero. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: WHERE precio IS NULL. Completa solo los nombres y valores del caso.
- Intermedia: IS NOT NULL y columna datetime. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparación precio=0 separada. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
