# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-clases-y-composicion.md) · [Capítulos](../capitulos/README.md)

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
