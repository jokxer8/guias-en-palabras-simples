# Pistas · 05 · Confirma altas y cambios con RETURNING

[Regresa al enunciado](../capitulos/05-altas-y-cambios-con-returning.md) · [Rectifica después del intento](05-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

RETURNING entrega filas insertadas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál ID corresponde a Regla?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Inserta dos artículos y registra IDs devueltos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): INSERT INTO entregas_practica(articulo,ubicacion) VALUES (...) RETURNING id,___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

BEGIN delimita ensayo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué ubicación debe volver a C?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Usa ID obtenido, cambia Regla a B y lee antes y después

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): UPDATE ... SET ubicacion='B' WHERE id=___ RETURNING ...

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

RETURNING vacío no prueba cambio

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa si no hay coincidencia?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara selección de ID inexistente y válido sin exigir secuencia continua

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): UPDATE ... WHERE id=ID_inexistente RETURNING id

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Ensaya el cambio con un ID que no existe, el 9. Revisa el registro original.

**Pista:** Cambia solo el WHERE y conserva la consulta después de ROLLBACK.

</details>
