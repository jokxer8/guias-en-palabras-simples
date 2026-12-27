# Pistas · 12 · Crea una cuenta con acceso de lectura

[Regresa al enunciado](../capitulos/12-crea-una-cuenta-con-acceso-de-lectura.md) · [Rectifica después del intento](12-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

GRANT SELECT admite permiso de objeto

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Necesita lector ver pedidos?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Define cuenta restringida y permiso solo catálogo

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): GRANT SELECT ON cafeteria_lab_permiso.___ TO ...

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Cuentas separadas evitan privilegios sobrantes

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Quién consulta facturas?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Traza matriz cuenta/objeto, prepara prueba denegada

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`GRANT SELECT ON ...___ TO ___`: completa tabla permitida e identidad autorizada; la tabla interna será la prueba negativa.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Prueba desde identidad limitada

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué evidencias prueban TLS y acceso mínimo?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Comprueba identidad, dos consultas y cifrado sin secretos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Registro: identidad ___ / permiso esperado ___ / lectura permitida ___ / lectura denegada ___ / TLS ___. Ejecuta solo comprobaciones autorizadas y no publiques secretos.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo](../capitulos/12-crea-una-cuenta-con-acceso-de-lectura.md)

La cuenta y los permisos son diferentes. El objeto pertenece a una base concreta. Una conexión cifrada no concede acceso a tablas.

Intenta escribir primero tu decisión y el resultado esperado.

</details>
