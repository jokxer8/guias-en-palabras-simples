# Pistas · 01 · Instancia, servicio, esquema y conexión

[Regresa al enunciado](../capitulos/01-instancia-servicio-esquema-y-conexion.md) · [Rectifica después del intento](01-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

SYS_CONTEXT lee valor de sesión

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué dato identifica esquema?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Pide solo atributo de esquema con encabezado

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT SYS_CONTEXT('USERENV', '___') AS ___ FROM DUAL;`: completa atributo y alias que corresponden al esquema.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

DUAL devuelve una fila

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué dos campos pide intermedio?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Solicita SESSION_USER y SERVICE_NAME separados

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT SYS_CONTEXT(...), SYS_CONTEXT(...) FROM DUAL

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Usuario y esquema no garantizan instancia

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué cambia si dos conexiones tienen mismo servicio?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara ambas fichas autorizadas y registra dato faltante

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Ficha por sesión: esquema ___ / servicio ___ / usuario ___ / conclusión sobre instancia ___. Selecciona qué atributos consultar y separa dato observado de dato deducido.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. DUAL aporta una sola fila.
2. Reduce las expresiones de SELECT a dos y deja una coma entre ellas.
3. El segundo argumento de SYS_CONTEXT decide qué dato preguntas.

</details>
