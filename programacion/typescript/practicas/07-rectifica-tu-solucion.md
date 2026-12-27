# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-clases-y-composicion.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Clase con constructor y método `importe(unidades:number):number` devuelve 12 y 0.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~typescript
class TarifaPagina {
    precio: number;
    constructor(precio: number) {
        this.precio = precio;
    }
}
class OrdenImpresion {
    paginas: number;
    tarifa: TarifaPagina;
    constructor(paginas: number, tarifa: TarifaPagina) {
        this.paginas = paginas;
        this.tarifa = tarifa;
    }
    importe(): number {
        return this.paginas * this.tarifa.precio;
    }
}
console.log(new OrdenImpresion(8, new TarifaPagina(3)).importe());
console.log(new OrdenImpresion(0, new TarifaPagina(3)).importe());
console.log(new OrdenImpresion(2, new TarifaPagina(7)).importe());
~~~
Esperas 24, 0 y 14. Cambia la tarifa de la primera orden a 4 y espera 32. El cálculo es de laboratorio y no valida entradas externas.

**Comprobación editorial:** Sintaxis cotejada con documentación oficial. Siete comprobaciones equivalentes de resultados JavaScript en V8 aislado, todas correctas; no constituyen compilación TypeScript. Compilación, diagnósticos estáticos y Playground pendientes.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Los importes son 16 y 0, luego 24 para segundo; compartir tarifa no mezcla la duración.

**Diagnóstico orientativo:** Dos turnos dan igual importe aunque tienen horas distintas: revisa `this` y el objeto que recibe cada duración.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
