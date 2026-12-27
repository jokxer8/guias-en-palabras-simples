# 04 · Rectifica tu solución

[← Capítulo](../capitulos/04-condiciones-uniones-null-y-estrechamiento.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

`if (lectura === null)` distingue ausente; cero no se descarta por ser falso en contexto lógico.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~typescript
let distancia: number | string | null = 6;
if (typeof distancia === "number") {
    console.log(distancia * 2);
} else if (distancia === null) {
    console.log("Sin registro");
} else {
    console.log(distancia);
}
~~~

Al editar el valor inicial para cada caso, esperas 12, 0, "Sin registro" y "No recorrida".

Compara con tu predicción y corrige solo lo necesario.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Resultados 5,13,cerrado y aviso de ausencia; `typeof` restringe el tipo y `=== null` discrimina null.

**Diagnóstico orientativo:** Aparece «Sin registro» para cero: identifica una comprobación de verdad en lugar de comparación explícita.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
