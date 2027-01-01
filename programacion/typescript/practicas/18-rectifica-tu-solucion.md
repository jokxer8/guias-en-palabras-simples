# 18 · Rectifica tu solución

[← Capítulo](../capitulos/18-practicas-avanzadas.md) · [Capítulos](../capitulos/README.md)

Consulta después del intento.

<details>
<summary>Reto Fácil · Respuesta y razonamiento</summary>

false,true,true,true,false. Variante falla en 6; restaura <=. '4' no satisface number: tsc debe diagnosticar; Node puede convertir implícitamente. Reintenta 3→true,8→false. No afirmar diagnóstico si no hubo tsc.

En una carpeta aislada siguiendo [11](../capitulos/11-configuracion-tsc-y-tsconfig-estricto.md), guarda `src/regla.ts`:

~~~typescript
export function acepta(n: number): boolean { return n>=2 && n<=6; }
~~~

En `src/main.ts`:

~~~typescript
import { acepta } from "./regla.js";
console.log(acepta(1), acepta(2), acepta(4), acepta(6), acepta(7));
~~~

Usa el tsconfig estricto de 11 con la raíz de fuentes de 12: `"rootDir":"src"` y `"include":["src/*.ts"]` (include va fuera de compilerOptions). Así ambos archivos quedan en salida/. Después compila `tsc --project tsconfig.json`; solo con éxito ejecuta `node salida/main.js`. Para la contraprueba de tipo agrega `acepta("4")` en una copia y comprueba diagnóstico (o anota pendiente).

</details>

<details>
<summary>Reto Intermedia · Respuesta y razonamiento</summary>

0,6,15 frente a 0,4,10; restaura factor 3. Contrato number resulta igual, así que tsc no detecta esa regla errónea. Reintento 4→12. Usa copia local como 12.

Reutiliza exactamente la preparación de [12](../capitulos/12-dependencias-y-tipos-declarados.md) en una carpeta diferente. Archivo lib/tiempo.js: `exports.calcular = function(n) { return n*3; };`. Archivo lib/tiempo.d.ts: `export function calcular(n:number):number;`. Archivo src/main.ts:

~~~typescript
import { calcular } from "../lib/tiempo.js";
function estimar(n: number): number { return calcular(n); }
console.log(estimar(0), estimar(2), estimar(5));
~~~

Mantén el tsconfig de 12 y la misma firma. Cambia el factor en la implementación local, recompila y compara las salidas; restaura 3 y verifica.

</details>

<details>
<summary>Reto Difícil · Respuesta y razonamiento</summary>

null,null,0,6,15,null,8. !cantidad falla 0; <5 falla 5. Corrige igualdad y <=; conservar entrada evita efectos inesperados. Reintento cantidad3 precio2→6; cantidad-2→null. Si tsc no disponible no certifiques compilación.

~~~typescript
interface Pedido { cantidad: number | null; precio: number }
function total(p: Pedido): number | null {
    if (p.cantidad === null) return null;
    if (p.cantidad<0 || p.cantidad>5) return null;
    return p.cantidad*p.precio;
}
console.log(total({cantidad:null,precio:3}), total({cantidad:-1,precio:3}));
console.log(total({cantidad:0,precio:3}), total({cantidad:2,precio:3}));
console.log(total({cantidad:5,precio:3}), total({cantidad:6,precio:3}));
const q: Pedido = {cantidad:2,precio:4};
console.log(total(q), q.cantidad, q.precio);
~~~

El dominio garantiza cantidades enteras o null y precios enteros no negativos; aquí no se valida si un número decimal o dato externo cumple ese contrato. Las mutaciones se prueban en copias separadas; no hay asignación a q.

</details>

<details>
<summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h false,true,true,true,false; 7 días null,0,12,20,null; 30 días correcto 0,4,8; variante 2,4,6. El 2 por sí solo no detecta el defecto.

</details>

**Nuevo intento:** aplica el cambio y conserva evidencia de autonomía y entorno.
