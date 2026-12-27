# 04 · Rectifica tu solución

[← Capítulo](../capitulos/04-condiciones-uniones-null-y-estrechamiento.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~typescript
let lectura: number | null = 0;
if (lectura === null) {
    console.log("Sin registro");
} else {
    console.log("Existe:", lectura);
}
~~~
Primero muestra Existe: 0. Cambia inicialización a null y recompila: Sin registro.

**Si tu intento falla:** if (lectura) descartaría cero aunque es dato válido.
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

**Si tu intento falla:** No apliques la multiplicación antes de seleccionar rama, null y texto no son cantidades.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~typescript
let contador: number | string | null = 0;
if (typeof contador === "number") {
    console.log(contador + 5);
} else if (contador === null) {
    console.log("Sin registro");
} else {
    console.log(contador);
}
~~~
Prueba inicialización 0,8,"cerrado",null en cuatro ejecuciones independientes: espera 5,13,cerrado,Sin registro. La primera rama incluye cero; no uses una condición de verdad general.

**Diagnóstico:** En el programa defectuoso publicado, 0 cumple la primera comparación explícita y el resto de las ramas no se evalúa. Elimina esa rama especial y deja que `typeof contador === "number"` trate todos los números. No atribuyas al lenguaje un fallo que proviene de la regla; una condición basada en verdad general también podría confundir cero y ausencia, pero no es la causa concreta de este programa.

**Si tu intento falla:** Si 0 no se incrementa a 5, la condición no distinguió ausencia de valor.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Comprueba 0 y null con mensajes de existencia. Conserva tu predicción y registra qué ocurrió.


## Repaso · Temperatura

~~~typescript
let lectura: number | string | null = -1;
if (typeof lectura === "number") {
    if (lectura < 0) {
        console.log("Bajo cero");
    } else {
        console.log("Lectura disponible");
    }
} else if (lectura === null) {
    console.log("Sin registro");
} else {
    console.log(lectura);
}
~~~

Prueba −1, 0, 8, "Mantenimiento" y null: Bajo cero, Lectura disponible, Lectura disponible, Mantenimiento, Sin registro. Si usas `<= 0`, cero entra erróneamente en Bajo cero. La condición interior decide lo que significa una lectura **después** de estrechar el tipo; la ausencia no se compara con un número. No exige funciones ni conversiones nuevas.
