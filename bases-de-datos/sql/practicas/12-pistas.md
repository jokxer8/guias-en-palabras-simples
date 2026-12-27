# Pistas · 12 · Consulta con parámetros y permisos mínimos

[Regresa al enunciado](../capitulos/12-consulta-con-parametros-y-permisos-minimos.md) · [Rectifica después del intento](12-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Parámetro es dato enlazado

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué valor representa pendiente?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Conserva SQL fijo y cambia solo argumento

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE estado = ? ; enlaza ___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Consulta parametrizada reutilizable

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasaría con estado inexistente?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Prueba abierto y ausente con misma plantilla

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE estado = ? ; argumentos 'abierto' y otro no existente

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

SQLite no tiene GRANT por usuario

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Quién puede abrir el archivo con permisos de escritura?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Contrasta lectura permitida y escritura bloqueada de la aplicación

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): Diseño: acceso archivo lectura → conexión → SELECT parametrizado

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo](../capitulos/12-consulta-con-parametros-y-permisos-minimos.md)

Conserva el SELECT. Cambia únicamente el valor asociado al primer parámetro.

Intenta escribir primero tu decisión y el resultado esperado.

</details>
