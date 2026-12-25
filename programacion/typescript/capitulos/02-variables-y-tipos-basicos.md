# 02 · Variables y tipos básicos

[← Capítulo 01](01-entorno-y-primer-programa.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 03 · Arrays, tuplas y literales](03-arrays-tuplas-y-literales.md)

**Meta:** Detectar asignaciones incompatibles y calcular un total.

## Antes de escribir: un precio no es un nombre

Una tienda desea mostrar un marcador, calcular cuánto cuestan cuatro unidades de seis pesos y saber si el artículo está disponible. Cada dato tiene una función distinta. Un número admite operaciones; un nombre describe el artículo; un dato de disponibilidad responde verdadero o falso.

- Una **variable** es un nombre asociado a un valor. `const` declara un nombre al que no vamos a asignar otro valor; `let` permite reasignarlo. Hoy utilizaremos `const` y, para cambiar la cantidad, editaremos su valor inicial y volveremos a ejecutar.
- Tras el nombre, los dos puntos `:` introducen una anotación de tipo: `number` para números (enteros o decimales), `string` para texto y `boolean` para verdadero o falso (`true` o `false`, sin comillas). Una anotación no se imprime ni convierte el dato por sí sola.
- `=` asigna el valor situado a la derecha; `*` multiplica. El compilador comprobará la compatibilidad de tipos, y JavaScript realizará la cuenta al ejecutar.
- En `console.log()`, estudiada antes, una coma **fuera de las comillas** separa argumentos. Cada argumento es un valor que pasamos a la función. El número no va entre comillas, pero el texto sí. El punto y coma termina cada instrucción.

### ¿Por qué?

Si escribes la cantidad como texto por equivocación, es posible que JavaScript siga ejecutando operaciones con consecuencias inesperadas. TypeScript ayuda a detectar inconsistencias antes.

### ¿Para qué?

Para describir datos básicos, calcular un total y comprobar por separado los tipos y el resultado.

![4 unidades × 6 pesos; number · string · boolean; Marcador · 24 · true.](../assets/mapa-02.svg)

### ¿Cómo?

**1.** Abre el Playground del capítulo 01. Antes de escribir el programa, calcula cuatro veces seis: 24. La disponibilidad será verdadera. El precio, la cantidad y el total deben ser números.

**2.** Escribe primero los cuatro datos iniciales. Con esas líneas aún no hay salida; están definiendo valores.

~~~typescript
const cantidad: number = 4;
const precio: number = 6;
const producto: string = "Marcador";
const disponible: boolean = true;
~~~

**3.** Agrega la cuenta y el mensaje debajo, sin borrar los datos.

~~~typescript
const total: number = cantidad * precio;
console.log(producto, total, disponible);
~~~

Ejecuta Run. Esperas los tres valores `Marcador 24 true` (el formato de presentación puede variar). El JavaScript generado ya no necesita las anotaciones de tipo. En ruta local guarda el conjunto como `inventario.ts`; ejecuta `tsc --noEmitOnError inventario.ts` y, si compila correctamente, `node inventario.js`. La opción `--noEmitOnError` indica que no se debe generar salida nueva si existen errores de compilación.

**4.** Cambia temporalmente `cantidad: number = 4` por `cantidad: number = "4"`. El texto entre comillas no satisface el tipo declarado: el editor debe señalar una incompatibilidad (TS2322). No ejecutes mientras haya errores. Devuelve el valor a 4. Luego edita el valor inicial a 0, predice y comprueba que el total sea 0. No es un error de tipo.

### ¿Cuándo usarlo?

Cuando un dato tiene una clase conocida y quieres que el editor avise de usos incoherentes. Un tipo numérico no impide cantidades negativas ni comprueba precios reales: las reglas de negocio necesitan otras comprobaciones que veremos después.

### Práctica

Crea un programa nuevo para cinco carpetas de ocho pesos, con un nombre de producto y disponibilidad falsa. Predice el total. Luego cambia a dos carpetas y comprueba la diferencia. Intenta asignar texto al precio, observa el diagnóstico y corrígelo antes de ejecutar.

[Ver pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Comprobación:** Node.js 24.24.0 con evaluación TypeScript en memoria, sin comprobación de tipos, produjo los cuatro totales esperados (24, 0, 40 y 16). Verificación estática del diagnóstico TS2322, compilación con tsc y Playground pendientes. La eliminación de tipos al ejecutar no equivale a comprobarlos.

Fuentes: [Tipos cotidianos](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) · [Conceptos básicos](https://www.typescriptlang.org/docs/handbook/2/basic-types.html) · [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html).

[← Capítulo 01](01-entorno-y-primer-programa.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 03 · Arrays, tuplas y literales](03-arrays-tuplas-y-literales.md)
