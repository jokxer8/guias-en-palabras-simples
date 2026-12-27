# 03 · Arrays, tuplas y literales

[← Capítulo 02](02-variables-y-tipos-basicos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · Condiciones, uniones, null y estrechamiento](04-condiciones-uniones-null-y-estrechamiento.md)

**Meta:** Distinguir listas y posiciones con tipos.


### Antes de continuar

**Requisitos:** Editor/Playground oficial con comprobación estricta o `tsc --strict --noEmitOnError` y Node para ejecutar el JavaScript nuevo. Node por sí solo no certifica tipos.

**Recupera sin mirar:** Recuerda los tipos number y string y cómo se declara una constante. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Los índices comienzan en cero: `[1]` es segunda posición.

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

## Del ejemplo a una hipótesis

**Predice primero:** La lista tiene 4, 6 y 8. Antes de ver las instrucciones, registra primer valor y suma. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1.** Predice el total de 4, 6 y 8 y el primer valor.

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


![Lista, tupla y literal](../assets/mapa-03.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Arrays para colecciones; tuplas para pares de significado conocido y tipos literales para valores restringidos. Un literal no valida por sí solo datos externos en ejecución.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Guarda [8,1,3] en un array y recupera el primer y último dato.

**Aceptación:** Usa un arreglo de números y accede a la primera y última posición por índice, sin imprimir constantes de resultado.

#### 2 · Intermedia — transferencia

Crea una lista de tres cantidades de carpetas (3, 2 y 7), una ficha de nombre y precio ("Carpeta", 5), y el estado literal "nuevo". Muestra el segundo valor, el total de las tres cantidades y la ficha. Cambia la última cantidad a 0 y comprueba el nuevo total.

**Aceptación:** Entrega lista, tupla y estado con sus tipos; contrasta segundo valor, suma inicial y suma tras el cambio.

#### 3 · Difícil — creación y diagnóstico

Diseña una ficha tupla de un estante («Norte», 4), lista [4,0,6] y estado literal «nuevo»; prueba cambiar el segundo valor a 2 y el estado fuera de los admitidos.

**Incidencia sin causa revelada:** Se pide la segunda cantidad y aparece la tercera. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Coteja los valores de la tupla y la lista antes y después de modificar una posición; registra por separado el diagnóstico de un estado no admitido.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba accede índices, modifica array, literal inválido. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Con [9,4,2], lee primera y tercera posiciones por índice.
- En 7 días: Registra [4,6,1], ficha ["Regla",7] y estado "nuevo"; cambia último valor a 0.
- En 30 días: Modela estante ["Oeste",6], array [1,0,6], prueba segundo valor a 4 y estado "antiguo" no permitido.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Comprobación editorial:** Se cotejó la sintaxis con la documentación oficial de TypeScript. Se ejecutaron comprobaciones equivalentes del comportamiento JavaScript (14 verificaciones de longitudes, sumas y ramas entre ambos capítulos) en un entorno aislado V8. Compilación TypeScript, diagnósticos estáticos y Playground pendientes.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Tipos cotidianos](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) · [Tuplas](https://www.typescriptlang.org/docs/handbook/2/objects.html#tuple-types).

[← Capítulo 02](02-variables-y-tipos-basicos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · Condiciones, uniones, null y estrechamiento](04-condiciones-uniones-null-y-estrechamiento.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 04](04-condiciones-uniones-null-y-estrechamiento.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.
