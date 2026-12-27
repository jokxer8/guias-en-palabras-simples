# 08 · Genéricos

[← Capítulo 07](07-clases-y-composicion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Enumeraciones y guardas

**Meta:** Reutilizar una función conservando el tipo de sus entradas y resultado.

## Antes de escribir: una función para distintos tipos

Un registro de asistencia guarda dos nombres y otro registro guarda dos cantidades. Una función debe elegir un valor según una decisión, sin convertir todos los datos al mismo tipo.

- Un **genérico** describe una relación entre tipos que se concreta al invocar la función. `function elegir<T>(...): T` declara un parámetro de tipo llamado T entre los signos menor y mayor; aquí no son comparaciones. T representa un tipo aún por determinar.
- `primero: T, segundo: T` indica que ambos argumentos deben ser compatibles con el mismo tipo T; las comas separan parámetros. `usarSegundo: boolean` recibe true o false; `): T` declara que la función devuelve T. Las llaves delimitan el bloque y return devuelve el dato.
- `elegir<string>("Ana", "Luis", true)` fija explícitamente T como texto. También se puede dejar que TypeScript deduzca el tipo a partir de los argumentos: **inferencia**.
- Un resultado numérico puede usarse en sumas; un resultado de texto conserva métodos de cadena. `toUpperCase()` devuelve una copia en mayúsculas; el punto accede al método y los paréntesis lo ejecutan. `+` suma números; con texto puede concatenar. Retomamos `if`, `const`, `return`, `console.log` y el punto y coma.
- Los genéricos se eliminan al producir JavaScript. No validan por sí solos datos externos en ejecución.

### ¿Por qué?

Si escribes funciones distintas para texto y números con la misma lógica, tendrás que mantener código duplicado. Un genérico evita perder información del tipo como ocurriría al usar any.

### ¿Para qué?

Mantener la relación entre el tipo de los argumentos y el tipo del resultado.

![Entrada: Ana · Luis: tipo string; Genérico: elegir<T>: misma regla; Resultado: Luis: conserva el tipo.](../assets/mapa-08.svg)

### ¿Cómo?

**1.** Predice qué valor elegirá cada llamada. En el Playground con Strict activo, escribe:

~~~typescript
function elegir<T>(primero: T, segundo: T, usarSegundo: boolean): T {
    if (usarSegundo) {
        return segundo;
    }
    return primero;
}
const nombre = elegir<string>("Ana", "Luis", true);
const cantidad = elegir<number>(4, 9, false);
console.log(nombre.toUpperCase());
console.log(cantidad + 2);
~~~

Esperas LUIS y 6. La lógica de selección es idéntica en ambas llamadas; la anotación conserva tipos distintos. En local guarda `elegir.ts`; usa `tsc --strict --noEmitOnError elegir.ts` y, si compila, `node elegir.js`.

**2.** Invoca `elegir("Sol", "Mar", false)` sin indicar el tipo explícito: espera Sol. Para verificar el comportamiento de selección, cambia los booleanos del primer ejemplo: espera ANA y 11.

**3.** Escribe temporalmente `elegir<number>(4, "nueve", true)`. El compilador debe señalar que el segundo argumento no es compatible con number. Restáuralo. No uses una conversión de tipo para ocultar el error.

### ¿Cuándo usarlo?

Cuando varias operaciones usan la misma lógica sobre tipos distintos y es importante conservar la relación de tipos al retornar el resultado.

### Práctica

Diseña una función genérica reemplazarSi que reciba dato original, reemplazo y una condición lógica: si es verdadera devuelve el reemplazo; de lo contrario conserva el original. Usa números para corregir existencias y texto para cambiar una etiqueta. Comprueba 10 → 12 con condición verdadera, 10 → 12 con condición falsa y 'abierto' → 'cerrado' con condición verdadera. Prueba una llamada explícita que mezcle un número con texto: debe fallar la comprobación estática.

[Ver pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial. Nueve comprobaciones equivalentes de resultados JavaScript en V8 aislado, todas correctas; no constituyen compilación TypeScript. Compilación, diagnósticos estáticos y Playground pendientes.

Fuentes: [Genéricos e inferencia](https://www.typescriptlang.org/docs/handbook/2/generics.html).

[← Capítulo 07](07-clases-y-composicion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Enumeraciones y guardas
