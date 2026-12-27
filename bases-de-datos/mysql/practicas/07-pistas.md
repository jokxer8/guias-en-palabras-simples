# Pistas · 07 · Limpia texto y convierte una hora

[Regresa al enunciado](../capitulos/07-limpia-texto-y-convierte-una-hora.md) · [Rectifica después del intento](07-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

TRIM retira espacios

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué sucede con cadena solo espacios?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Aplica TRIM, luego NULLIF vacío y etiqueta ausencia

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): COALESCE(NULLIF(TRIM(valor),''),___)

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

CONVERT_TZ antes de DATE

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

03:59 UTC cae en qué día -04?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara conversiones de 03:59 y04:00

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`DATE(CONVERT_TZ(valor, '+00:00', ___))`: elige el desplazamiento y anota si cambia el día, antes de calcular la segunda fila.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Día UTC no es día local

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué cambia usando +02?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara DATE antes/después de conversión con ambos datos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): DATE(CONVERT_TZ(valor,'+00:00',___))

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Obtén el día local de `2026-12-19 05:00:00` UTC. Prueba también `TRIM(NULL)`.

**Pista:** Primero convierte a -04:00. NULL sigue siendo NULL al pasar por TRIM.

</details>
