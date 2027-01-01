# Pistas · 18 · Práctica intermedia: reglas y PL/SQL

[Regresa al enunciado](../capitulos/18-practica-intermedia-reglas-y-plsql.md) · [Rectifica después del intento](18-rectifica-tu-solucion.md)

Abre una pista a la vez y registra cuál necesitaste.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

Valida primero entradas no permitidas.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué resultado hay en 4 exactamente?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Compara un valor por debajo, igual y por encima del umbral.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

IF n IS NULL OR n < 0 THEN RETURN ___; END IF; IF n ___ 4 THEN RETURN ___;

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

SELECT INTO necesita exactamente una fila.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué objetivo obtiene un valor válido de cero?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Prueba cantidad de coincidencias en cada caso; no agregues COUNT para fingir NO_DATA_FOUND.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

SELECT valor INTO saldo FROM (...) WHERE id=objetivo; EXCEPTION WHEN ___ THEN ... WHEN ___ THEN ...

</details>

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

COMMIT confirma; ROLLBACK deshace cambios sin confirmar de la transacción.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué registro contradice unicidad y cuál contradice el límite?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Verifica el lote completo antes de confirmar y preserva valor original 2.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Fallas IDs ___ y ___; decisión ___; estado final ___

</details>
