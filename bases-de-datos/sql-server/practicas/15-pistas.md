# Pistas · 15 · Práctica avanzada: respaldo restaurado y control de acceso con datos ficticios

[Regresa al enunciado](../capitulos/15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md) · [Rectifica después del intento](15-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Inventario antes de respaldo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántas filas y unidades de origen?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Ordena por id y registra total siete

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT COUNT(___),SUM(___) FROM dbo.Piezas`: decide conteo y campo numérico antes de la copia.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Restauración debe ser destino nuevo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué filas/definiciones deben aparecer?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Coteja tanto filas como suma y contexto

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT DB_NAME(); SELECT ... FROM dbo.Piezas ORDER BY id

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Rol sin UPDATE no es admin

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué evidencia confirma SELECT sí y UPDATE no?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Evalúa permisos efectivos del usuario ficticio, devuelve identidad

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): EXECUTE AS USER=...; HAS_PERMS_BY_NAME(...); REVERT

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md)

Usa un .bak y rutas de archivos nuevos; el nombre del destino por sí solo no evita que una ruta colisione. Verificar filas y verificar permisos son controles independientes.

Anota las decisiones y la predicción antes de consultar la [solución](15-rectifica-tu-solucion.md).

</details>
