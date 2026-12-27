# Pistas · 02 · Primera consulta: DUAL y tipos

[Regresa al enunciado](../capitulos/02-consulta-inicial-dual-y-tipos.md) · [Rectifica después del intento](02-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

* multiplica valores numéricos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuánto cuesta4×30?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Usa DUAL y alias total sin crear tabla

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT ___ * ___ AS total FROM DUAL;`: elige los dos operandos numéricos indicados y anticipa el resultado.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Alias no modifica texto

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué cambia al pasar de2 a3 visitas?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Calcula ambos y conserva etiqueta

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT ___*75 AS importe,'Visitas' AS actividad FROM DUAL

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

CAST mantiene tipo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué subtotal corresponde a factor cero?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Presenta cantidad5 y0 en pruebas independientes

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`CAST(___ * 20 AS NUMBER(8,2)) AS subtotal` en una columna; completa el texto de la otra columna sin cambiar su tipo. Decide la cantidad en las dos pruebas.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Multiplica cantidad por precio; no pongas comillas a los números.
2. Usa CAST con NUMBER y VARCHAR2, y nombra las columnas con AS.
3. DUAL permite hacer la prueba sin crear una tabla.

</details>
