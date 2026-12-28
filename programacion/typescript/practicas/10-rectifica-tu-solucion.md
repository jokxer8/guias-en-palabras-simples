# 10 · Rectifica tu solución

[← Capítulo](../capitulos/10-modulos.md) · [Capítulos](../capitulos/README.md)

Consulta después de tu intento. Resultados previstos; la validación del entorno tiene su registro separado.

<details><summary>Reto Fácil · Respuesta y razonamiento</summary>

medidas.ts: `export function doble(n:number):number { return n*2; }`. prueba.ts: `import { doble } from "./medidas"; console.log(doble(0)); console.log(doble(3)); console.log(doble(-2));`. Compila los dos archivos con las opciones enseñadas y ejecuta prueba.js en salida. Salidas 0,6,-4. Si multiplicas por 2 pero eliminas negativos, el último caso falla. Repite con -5, 1.

</details>

<details><summary>Reto Intermedia · Respuesta y razonamiento</summary>

cobro.ts: `export function cobrar(p:number,c:number):number { return p*c+5; }`. tienda.ts: `import { cobrar } from "./cobro"; console.log(cobrar(3,4));`. encargo.ts: `import { cobrar } from "./cobro"; console.log(cobrar(2,7));`. Salidas 17,19; al cambiar +5 por +8 serán 20,22. Una copia de la regla en encargo conservaría 19. Compila de nuevo y ejecuta ambas salidas. Alternativa: constante interna tarifa en cobro, mismo comportamiento. Repite con (4,3), (5,5).

</details>

<details><summary>Reto Difícil · Respuesta y razonamiento</summary>

servicios.ts: `export function restante(total:number,consumido:number):number { return total-consumido; }`. lector.ts: `import { restante } from "./servicios"; console.log(restante(9,4)); console.log(restante(5,5));`. otro.ts: `import { restante } from "./servicios"; console.log(restante(15,3));`. El compilador diagnostica que saldo no está exportada, antes de ejecutar. Corrección: importar y llamar restante; resultados 5,0 y 12. Otra alternativa es renombrar la función exportada y ajustar todas las importaciones, sin duplicar. Repite con (4,6); el resultado negativo muestra que la regla resta y no limita a cero.

</details>

**Un intento nuevo sin consultar:** Separa módulo triple.ts y uso.ts para triplicar 2 y -1. Anota evidencia y grado de ayuda.

<details><summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h: triple(2)=6 y triple(-1)=-3; la función vive en triple.ts. 7 días: 11 y 14 con +3; 14 y 17 con +6, solo tarifa.ts cambia. 30 días: diferencias 13 y -3; para rechazar exceso la regla central puede comparar gasto > límite y retornar una señal clara antes de restar. Ambos consumidores deben usar esa misma decisión.

</details>
