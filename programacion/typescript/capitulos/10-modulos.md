# 10 · Módulos

[← Capítulo 09](09-enumeraciones-y-guardas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente 11 · Configuración tsc y tsconfig estricto](11-configuracion-tsc-y-tsconfig-estricto.md)

**Meta:** Separar una operación reusable de sus consumidores y comprobar que un cambio afecta a ambos sin duplicar fórmulas.

### Antes de continuar

**Requisitos:** Retoma [funciones](05-funciones-y-retorno.md) y [tipos básicos](02-variables-y-tipos-basicos.md). Para práctica real necesitas tsc y Node ya disponibles; el Playground de un archivo sirve para explorar sintaxis, no para certificar estas importaciones locales.

**Recupera sin mirar:** Escribe una función total(precio:number,cantidad:number):number y explica por qué dos consumidores no deberían copiar su fórmula.

## Antes de escribir

Un taller calcula costos para presupuestos y recibos. Si la fórmula cambia, sería fácil corregir solo una de las copias. Los módulos permiten tener una regla en un archivo y usarla desde otros.

- Un módulo es aquí un archivo con `export` o `import`. `export function ...` hace accesible una función; no la ejecuta. Las funciones no exportadas quedan internas al módulo.
- `import { total } from "./calculos";` trae el nombre total exportado por el otro archivo. Las llaves seleccionan exportaciones nombradas (no crean un objeto aquí), from indica origen, comillas delimitan ruta. `./` significa «misma carpeta» y no es un operador matemático. El nombre debe coincidir exactamente, incluyendo mayúsculas.
- Preparación auxiliar (B): en este capítulo usaremos salida CommonJS, un formato que Node entiende. En una carpeta vacía crea archivos .ts; el compilador produce archivos .js. La opción `--module commonjs` selecciona ese formato, `--target es2020` el nivel de JavaScript de salida, `--strict` activa comprobaciones estrictas, `--noEmitOnError` evita generar nuevos JS si hay errores, `--outDir salida` escribe resultados en una carpeta llamada salida. Si tsc no existe, no ejecutes JS antiguo; usa el recorrido conceptual y marca pendiente. No vamos a configurar un proyecto web ni tsconfig hasta el próximo capítulo. Asegúrate de que la carpeta de práctica y sus padres no tengan un package.json con `"type":"module"`, que cambiaría cómo Node interpreta .js. Si ocurre, elige otra carpeta de práctica independiente; no cambies proyectos existentes.
- La dirección de dependencia es consumidor → módulo de cálculo: éste no necesita importar al consumidor. Es válido exportar varias funciones e importar solo las utilizadas. Un módulo no obliga a separar cada línea de código.


### ¿Por qué y para qué?

Compartir una función centraliza su mantenimiento: dos pantallas pueden calcular con la misma regla sin copiar el código. Las importaciones hacen explícito quién necesita qué.

## Del ejemplo a una hipótesis

**Predice primero:** Dos pedidos cuestan 3×4 y 2×5. Predice lo que imprimirán dos consumidores del mismo cálculo antes de abrir los archivos.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

Crea una carpeta nueva sin archivos previos y tres archivos con el editor.

`calculos.ts`:

~~~typescript
export function total(precio:number,cantidad:number):number {
    return precio * cantidad;
}
~~~

`presupuesto.ts`:

~~~typescript
import { total } from "./calculos";
console.log(total(3,4));
~~~

`recibo.ts`:

~~~typescript
import { total } from "./calculos";
console.log(total(2,5));
~~~

La función vive en un único archivo. Desde la terminal situada en esa carpeta, ejecuta:

~~~bash
tsc --strict --noEmitOnError --module commonjs --target es2020 --outDir salida calculos.ts presupuesto.ts recibo.ts
~~~

Comprueba el estado de la compilación antes de ejecutar los dos programas. Si finaliza bien, usa `node salida/presupuesto.js` y `node salida/recibo.js`. Salidas previstas: 12 y 10.

Ahora la nueva política del taller añade 2 pesos a cada pedido. Cambia únicamente la expresión de retorno de total a `precio * cantidad + 2`. Recompila; espera 14 y 12. Si uno de los consumidores conserva una fórmula local, su salida anterior detectará la duplicación.

En una copia de prueba escribe `import { suma } from "./calculos";` y observa el diagnóstico de exportación inexistente. Restaura el nombre, recompila y verifica ambos resultados. Si faltan herramientas, dibuja dependencias y predice el error; no inventes una ejecución. En versiones recientes de TypeScript, la resolución node10 está obsoleta; si tu compilador informa tal diagnóstico, pasa al capítulo 11 y usa el modo nodenext, con la carpeta de práctica CommonJS y archivos incluidos, no desactives la comprobación.

![Regla calculos.ts exporta total; Importación dos consumidores misma función; Verificación compilar y probar ambas salidas](../assets/mapa-10.svg)

</details>

### ¿Cuándo usarlo?

Usa módulos cuando varias piezas necesiten una misma regla, cuando quieras probar funciones aisladas o separar presentación y cálculo. Evita dividir sin propósito o crear dependencias circulares.

### Prácticas independientes

Usa datos ficticios, anota tu predicción y conserva código o traza y resultado. Resuelve sin ver las ayudas primero; si no hay entorno, marca ejecución pendiente.

#### 1 · Fácil — compartir

Crea medidas.ts y prueba.ts. Exporta una función doble(n:number) y úsala en prueba para 0, 3 y -2. Entrega archivos separados y resultados.

**Aceptación:** El consumidor importa la función, no la define; conserva cero y signo negativo; tres salidas verificables.

#### 2 · Intermedia — dos consumidores

Una papelería cobra 5 pesos por envolver cada pedido, más precio × cantidad. Diseña cobro.ts con una función reutilizable; crea tienda.ts para (3,4) y encargo.ts para (2,7). Cambia en el módulo solo la tarifa de 5 a 8 y prueba ambos consumidores antes/después.

**Aceptación:** La modificación ocurre en un único archivo de regla; ambos resultados se actualizan y no hay fórmula duplicada.

#### 3 · Difícil — investigar importación

Archivo servicios.ts exporta una función llamada restante que recibe total y consumido y devuelve total menos consumido. lector.ts intenta importar { saldo } desde "./servicios" y usar saldo(9,4). Comprueba qué falla; repara sin duplicar la función, añade una llamada con (5,5), y crea otro consumidor para (15,3) usando la misma regla. Entrega diagnóstico, cambio y salidas.

**Aceptación:** Verifica el nombre exportado y el importado, recompila y ejecuta ambos consumidores con los datos exactos; no basta que uno funcione.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica tu decisión, registra cualquier síntoma y el caso que lo detecta.
- En 24 h: Separa módulo triple.ts y uso.ts para triplicar 2 y -1.
- En 7 días: Crea módulo tarifa.ts y dos consumidores para sumar 3 a una cantidad; cambia la tarifa a 6 y registra ambas salidas con entradas 8 y 11.
- En 30 días: Una regla de presupuesto debe calcular diferencia entre límite y gasto. Dos consumidores necesitan casos (20,7) y (10,13). Diseña sus archivos y decide dónde corregir si quieres rechazar una operación que excede; no hace falta implementar el rechazo si aún no sabes cómo.

[Ver pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Comprobación editorial 3.2:** ejercicio y contrapruebas de diseño revisadas. Sintaxis contrastada con documentación oficial; ver registro de alcance técnico separado en [VALIDACION-2026-12-28](../VALIDACION-2026-12-28.md). Compilación tsc y diagnósticos estáticos pendientes. Validación pedagógica con estudiantes pendiente.

Fuentes: [Módulos](https://www.typescriptlang.org/docs/handbook/2/modules.html) · [opción module](https://www.typescriptlang.org/tsconfig/module.html) · [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html).

[← Capítulo 09](09-enumeraciones-y-guardas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente 11 · Configuración tsc y tsconfig estricto](11-configuracion-tsc-y-tsconfig-estricto.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta entorno, registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) se usa al cerrar módulo, no para esta lectura.
