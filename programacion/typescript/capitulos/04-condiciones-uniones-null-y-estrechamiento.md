# 04 · Condiciones, uniones, null y estrechamiento

[← Capítulo 03](03-arrays-tuplas-y-literales.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Funciones y retorno

**Meta:** Tratar casos de tipos alternativos y datos ausentes.

## Antes de escribir: no todos los datos permiten calcular

En un registro de pedidos una cantidad puede ser un número, el texto "Pendiente" o un valor ausente. No queremos multiplicar un texto ni interpretar la ausencia como cero.

- Una **unión de tipos** permite alternativas. La barra vertical `|` entre tipos significa uno u otro; `number | string | null` permite números, texto o el valor especial `null` (ausencia explícita). No lleva comillas.
- Una **condición** es una expresión verdadera o falsa. `===` comprueba igualdad estricta sin convertir tipos; no es `=`, que asigna. `typeof` pregunta la clase de un valor en ejecución y devuelve texto; compararlo con `"number"` permite reconocer números.
- `if (condición) { ... }` ejecuta las instrucciones entre llaves si la condición es verdadera. Los paréntesis contienen la condición; las llaves delimitan el bloque. `else if` comprueba otra condición si la anterior fue falsa; `else` maneja los casos restantes. Los puntos suspensivos de la descripción son solo un marcador, no se escriben.
- El **estrechamiento** es el refinamiento que realiza TypeScript cuando una condición descarta alternativas. Tras comprobar `typeof dato === "number"`, el bloque numérico puede usar el dato como número.
- Utilizaremos `let` para cambiar un valor entre pruebas, `*` para multiplicar dos números y `console.log()` para mostrar el resultado. Las comillas indican texto; los dos puntos anotan tipos; el punto y coma termina las instrucciones.

### ¿Por qué?

Así puedes conservar casos distintos sin confundirlos ni desactivar la comprobación de tipos.

### ¿Para qué?

Para presentar un resultado que refleje qué información tienes y calcular solo cuando procede.

![Dato, comprobación y decisión](../assets/mapa-04.svg)

### ¿Cómo?

**1.** En el Playground activa la opción Strict (comprobación estricta) o, como mínimo, strictNullChecks (verifica valores nulos). En local guarda el archivo como `pedido.ts`; `tsc --strict --noEmitOnError pedido.ts` activa comprobaciones estrictas e impide generar un JavaScript nuevo con errores.

**2.** Para 3 unidades a 5 pesos, anticipa 15. Escribe:

~~~typescript
let dato: number | string | null = 3;
if (typeof dato === "number") {
    console.log(dato * 5);
} else if (dato === null) {
    console.log("Sin dato");
} else {
    console.log(dato);
}
~~~

Ejecuta Run o, tras compilar correctamente, `node pedido.js`. Esperas 15.

**3.** Cambia únicamente el valor inicial de dato por `null`, comprueba "Sin dato". Cambia por `"Pendiente"` y comprueba ese texto. Finalmente con 0 esperas 0, no "Sin dato". No necesitas convertir el valor nulo.

**4.** Prueba temporalmente el siguiente ejemplo por separado. El compilador estricto debe señalar que el valor puede ser nulo y que la operación no admite todas las alternativas. No lo ejecutes con errores; corrige con las comprobaciones anteriores.

~~~typescript
let dato: number | string | null = null;
console.log(dato * 5);
~~~

El valor específico de una variable puede estrecharse también por su asignación. No uses el mensaje exacto de diagnóstico como única comprobación; puede variar según la versión.

### ¿Cuándo usarlo?

Cuando una entrada admite alternativas conocidas, y cada alternativa requiere una respuesta diferente. Una comprobación de tipo no garantiza que un precio sea válido: después podrás aplicar reglas adicionales.

### Práctica

Registra una distancia en kilómetros como número, "No recorrida" o null. Si es número muestra el doble; si es null muestra "Sin registro"; de lo contrario muestra el texto. Comprueba 6, 0, null y "No recorrida".

[Ver pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Comprobación editorial:** Se cotejó la sintaxis con la documentación oficial de TypeScript. Se ejecutaron comprobaciones equivalentes del comportamiento JavaScript (14 verificaciones de longitudes, sumas y ramas entre ambos capítulos) en un entorno aislado V8. Compilación TypeScript, diagnósticos estáticos y Playground pendientes.

Fuentes: [Estrechamiento](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) · [strictNullChecks](https://www.typescriptlang.org/tsconfig/strictNullChecks.html).

[← Capítulo 03](03-arrays-tuplas-y-literales.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Funciones y retorno
