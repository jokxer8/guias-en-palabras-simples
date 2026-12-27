# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-clases-y-composicion.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~typescript
class Tarifa {
    precio: number;
    constructor(precio: number) { this.precio = precio; }
    importe(unidades: number): number { return unidades * this.precio; }
}
const tarifa = new Tarifa(4);
console.log(tarifa.importe(3), tarifa.importe(0));
~~~
12 y 0; el precio de la instancia lo define el constructor.

**Si tu intento falla:** Si el método devuelve constante 4, no obtiene 12 con 3 unidades.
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

**Si tu intento falla:** No fijes 3 pesos en OrdenImpresion: debe leer la tarifa de cada objeto.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~typescript
class TarifaHora {
    precio: number;
    constructor(precio: number) { this.precio = precio; }
}
class Turno {
    horas: number;
    tarifa: TarifaHora;
    constructor(horas: number, tarifa: TarifaHora) {
        this.horas = horas;
        this.tarifa = tarifa;
    }
    importe(): number { return this.horas * this.tarifa.precio; }
}
const tarifa = new TarifaHora(8);
const turnoA = new Turno(2, tarifa);
const turnoB = new Turno(0, tarifa);
console.log(turnoA.importe(), turnoB.importe());
turnoB.horas = 3;
console.log(turnoA.importe(), turnoB.importe());
~~~
Primero 16 y 0; luego 16 y 24. Ambas instancias comparten tarifa, pero horas son campos distintos. Si cambia A, inspecciona qué objeto modificaste.

**Diagnóstico orientativo:** Dos turnos dan igual importe aunque tienen horas distintas: revisa `this` y el objeto que recibe cada duración.

**Si tu intento falla:** Si ambos importes cambian, probablemente se compartió duración: solo precio se comparte, horas son campos propios.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Crea tarifa 3 y prueba 5 unidades y 0. Conserva tu predicción y registra qué ocurrió.
