# 03 · Arrays, tuplas y literales

[← Capítulo 02](02-variables-y-tipos-basicos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 04 · Condiciones, uniones, null y estrechamiento](04-condiciones-uniones-null-y-estrechamiento.md)

**Meta:** Distinguir listas y posiciones con tipos.

## Antes de escribir: una lista no es una ficha

Una papelería tiene tres cantidades de cuadernos. Además guarda una ficha con un nombre y su cantidad. Una lista sirve para muchos elementos de la misma clase; una ficha de dos posiciones necesita que cada posición tenga su tipo.

- Un **array** es una lista ordenada. En `number[]` los corchetes vacíos después del tipo indican una lista de números. Los corchetes después de `=` contienen los valores, separados por comas.
- Una posición o índice empieza en cero: `cantidades[0]` toma el primer valor; `cantidades[1]`, el segundo. No confundas esta regla de JavaScript con MATLAB, que empieza en 1.
- El punto en `cantidades.length` accede a la propiedad length, la cantidad de elementos. `+` suma números. `const` evita reasignar el nombre, pero no impide modificar elementos del array.
- Una **tupla** declara tipos por posición: `[string, number]` describe aquí una pareja texto-número. El orden es importante. `readonly` antes del tipo impide modificar sus posiciones mediante ese nombre durante la comprobación de tipos.
- Un **tipo literal** limita un dato a un valor exacto: `"pendiente"` después de los dos puntos exige ese texto concreto, no cualquier string.
- Recuerda: `:` anota el tipo, `=` asigna y el punto y coma termina la instrucción. `console.log()` muestra los argumentos separados por comas.

### ¿Por qué?

Si intercambias nombre y cantidad sin querer, una tupla tipada permite que TypeScript señale el error antes de la ejecución.

### ¿Para qué?

Para organizar colecciones y pequeños registros sin perder el significado de sus posiciones.

![Lista, tupla y literal](../assets/mapa-03.svg)

### ¿Cómo?

**1.** Predice el total de 4, 6 y 8: 18. El primer valor es 4.

**2.** Abre el Playground oficial del capítulo 01 o escribe el archivo `lista.ts` en el editor. Declara la lista y consulta las posiciones.

~~~typescript
const cantidades: number[] = [4, 6, 8];
console.log(cantidades[0], cantidades.length);
console.log(cantidades[0] + cantidades[1] + cantidades[2]);
~~~

**3.** Agrega una ficha ordenada y un estado exacto.

~~~typescript
const ficha: readonly [string, number] = ["Cuaderno", 8];
const estado: "pendiente" = "pendiente";
console.log(ficha[0], ficha[1], estado);
~~~

Ejecuta Run si no hay errores. Esperas `4 3`, luego `18`, y finalmente `Cuaderno 8 pendiente`. En la ruta local ejecuta `tsc --noEmitOnError lista.ts` y solo tras una compilación correcta, `node lista.js`, siguiendo lo aprendido.

**4.** Intercambia los valores de la ficha por `[8, "Cuaderno"]`: el compilador debe rechazar los tipos. Restaura. Cambia el valor de estado a `"enviado"`: debe rechazarlo también. Restaura. Una lista normal puede quedar vacía; consultar una posición inexistente en JavaScript puede producir `undefined` (un valor no definido). No des por hecho que toda posición existe.

### ¿Cuándo usarlo?

Arrays para colecciones; tuplas para pares de significado conocido y tipos literales para valores restringidos. Un literal no valida por sí solo datos externos en ejecución.

### Práctica

Crea una lista de tres cantidades de carpetas (3, 2 y 7), una ficha de nombre y precio ("Carpeta", 5), y el estado literal "nuevo". Muestra el segundo valor, el total de las tres cantidades y la ficha. Cambia la última cantidad a 0 y comprueba el nuevo total.

[Ver pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Comprobación editorial:** Se cotejó la sintaxis con la documentación oficial de TypeScript. Se ejecutaron comprobaciones equivalentes del comportamiento JavaScript (14 verificaciones de longitudes, sumas y ramas entre ambos capítulos) en un entorno aislado V8. Compilación TypeScript, diagnósticos estáticos y Playground pendientes.

Fuentes: [Tipos cotidianos](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) · [Tuplas](https://www.typescriptlang.org/docs/handbook/2/objects.html#tuple-types).

[← Capítulo 02](02-variables-y-tipos-basicos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 04 · Condiciones, uniones, null y estrechamiento](04-condiciones-uniones-null-y-estrechamiento.md)
