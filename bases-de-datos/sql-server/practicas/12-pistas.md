# Pistas · 12 · Separa roles, privacidad y operación

[Regresa al enunciado](../capitulos/12-separa-roles-privacidad-y-operacion.md) · [Rectifica después del intento](12-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Vista proyecta columnas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué dato no debe salir?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Construye vista sin coste_interno

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`CREATE VIEW dbo.insumos_almacen AS SELECT ___, ___ FROM ___`: decide qué columnas mínimas necesita almacén e identifica tabla; omite datos internos.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Permiso debe probarse con identidad limitada

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué consulta debe denegarse?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara lectura de vista y tabla de origen

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): GRANT SELECT ON OBJECT::dbo.insumos_almacen TO ...

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Admin puede leer de todos modos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Si ambas funcionan, qué identidad y roles revisas?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Verifica permisos efectivos sin conceder más

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): EXECUTE AS USER=...; consulta positiva, negativa; REVERT

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/12-separa-roles-privacidad-y-operacion.md)

La vista de almacén solo presenta las dos columnas necesarias. La prueba negativa revisa la tabla original desde una cuenta de acceso limitado, no desde una cuenta administradora.

Anota tu predicción antes de consultar la [solución](12-rectifica-tu-solucion.md).

</details>
