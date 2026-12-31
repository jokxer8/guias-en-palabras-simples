# Pistas · 15 · Contexto, SQL dinámico y permisos

[Regresa al enunciado](../capitulos/15-contexto-sql-dinamico-enlaces-y-permisos.md) · [Rectifica después del intento](15-rectifica-tu-solucion.md)

Abre una pista a la vez y registra la última que necesitaste.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

Un bind es un valor, no parte de la sintaxis.

</details>

<details><summary>Pista 2 · Pregunta</summary>

En qué orden aparecen :n y :p?

</details>

<details><summary>Pista 3 · Comprueba</summary>

INTO recibe el resultado, USING los operandos.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

EXECUTE IMMEDIATE 'SELECT :n * :p FROM dual' INTO total USING ___, ___;

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

USERENV distingue atributos de la sesión.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Identidad de sesión no es el esquema de resolución.

</details>

<details><summary>Pista 3 · Comprueba</summary>

Consulta desde DUAL; no cambies la sesión.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

SELECT SYS_CONTEXT('USERENV', ___), SYS_CONTEXT('USERENV', ___) FROM dual;

</details>

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

El nombre de objeto no se puede pasar como valor bind.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué destino está confirmado?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Rechaza antes de construir texto si destino no autorizado.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Destino ___ permitido: plantilla fija; valor ___ como bind; otros: ___.

</details>
