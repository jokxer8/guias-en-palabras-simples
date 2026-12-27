# 05 · Funciones y retorno

[← Capítulo 04](04-condiciones-uniones-null-y-estrechamiento.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Definir parámetros y resultados que puedan reutilizarse.


### Antes de continuar

**Requisitos:** Editor/Playground oficial con comprobación estricta o `tsc --strict --noEmitOnError` y Node para ejecutar el JavaScript nuevo. Node por sí solo no certifica tipos.

**Recupera sin mirar:** Recuerda el tipo de un cálculo y el uso de `if`. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** El argumento ocupa un parámetro; devolver un número permite guardarlo y usarlo.

## Antes de escribir: una regla de cálculo con nombre

Una cafetería quiere calcular el importe de varios pedidos sin volver a escribir la misma multiplicación. Separaremos el cálculo de la pantalla donde aparece el total.

- Una **función** reúne instrucciones bajo un nombre. `function` anuncia su definición; el nombre que sigue es elegido por nosotros. En `function costo(cantidad: number, precio: number): number`, los paréntesis delimitan los **parámetros** (nombres que reciben datos). La coma separa los parámetros; los dos puntos conectan cada nombre con su tipo. Los dos puntos después del paréntesis indican el tipo del resultado. `number` exige un número.
- Las llaves `{ }` delimitan el bloque. `return` devuelve un resultado y termina la función; no imprime nada. El asterisco `*` multiplica y el punto y coma termina una instrucción.
- Una **llamada** como `costo(3, 6)` entrega argumentos (los valores concretos) en orden. Usa `const` si vas a conservar el resultado sin reasignar esa variable. `=` asigna el resultado y `console.log()` lo muestra. El punto de console.log accede a la función log de console.

### ¿Por qué?

Una regla central evita multiplicaciones repetidas que podrían quedar distintas al corregir el programa.

### ¿Para qué?

Reutilizar una operación, guardar su resultado y establecer qué tipos acepta y devuelve.

## Del ejemplo a una hipótesis

**Predice primero:** Una función calcula importes para 3 unidades a 6 y 5 unidades a 6; predice ambos retornos. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1.** Calcula primero 3 por 6 y 5 por 6. En el Playground con Strict activo, escribe:

~~~typescript
function costo(cantidad: number, precio: number): number {
    return cantidad * precio;
}
const pedidoA = costo(3, 6);
const pedidoB = costo(5, 6);
console.log(pedidoA);
console.log(pedidoB);
console.log(costo(0, 6));
~~~

**2.** Ejecuta Run y comprueba 18, 30 y 0. La función no necesita saber qué pedido se está calculando. Cada llamada recibe sus propios argumentos, y las variables guardan resultados distintos.

En local guarda como `costo.ts`. El comando `tsc --strict --noEmitOnError costo.ts`, aprendido en el capítulo anterior, activa comprobación estricta y evita generar JavaScript nuevo ante errores; solo si termina correctamente ejecuta `node costo.js`. No ejecutes una versión anterior del archivo si falla la compilación.

**3.** Cambia temporalmente `costo(3, 6)` a `costo("3", 6)`. Las comillas convierten 3 en texto, por eso la comprobación debe detectarlo. Luego restaura el número. Cambiar el retorno a texto también contradice el tipo number. No necesitas forzar los tipos para silenciar esos diagnósticos. El ejemplo presupone cantidades y precios válidos; el tipo number por sí solo no descarta negativos.


![Cantidad 3 y precio 6 pasan a la función costo, que devuelve 18 al programa.](../assets/mapa-05.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando necesitas repetir una regla con distintos datos, devolver un total o separar una operación de la interfaz.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Escribe función `precioTotal` con unidades y precio, ambos numéricos; prueba (2,9) y (0,9).

**Aceptación:** Define parámetros y retorno numéricos; llama la función con las dos entradas y conserva el resultado retornado.

#### 2 · Intermedia — transferencia

Define una función `tiempoTotal` que calcule minutos diarios por cantidad de días. Prueba 15 minutos durante 4 días, 10 durante 3 y 0 durante 9. Guarda el resultado y muéstralo, sin hacer la multiplicación fuera de la función.

**Aceptación:** Comprueba los tres casos sin repetir la multiplicación fuera de la función; registra el valor que se devuelve y el que se imprime.

#### 3 · Difícil — creación y diagnóstico

Una reserva combina dos sesiones: calcula minutos de una sesión con una función y suma resultados para (3,20) y (2,15); prueba segunda sesión cero.

**Incidencia sin causa revelada:** El cálculo impreso da correcto pero la suma de llamadas falla. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Suma dos retornos sin rehacer la fórmula, prueba el segundo aporte cero y explica el síntoma si se imprime en lugar de retornar.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba retorna y combina dos resultados. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Escribe función importe y prueba (3,4),(0,4).
- En 7 días: Calcula minutos 12×3, 5×6 y 0×2 utilizando una función.
- En 30 días: Suma sesiones (2,14),(3,10); prueba segunda cero y explica por qué un log en vez de return no permite sumarlas.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial. Doce comprobaciones equivalentes de resultados JavaScript en V8 aislado entre los dos capítulos; las 12 pasaron. Compilación TypeScript, diagnósticos estáticos y Playground pendientes.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Funciones](https://www.typescriptlang.org/docs/handbook/2/functions.html) · [Tipos cotidianos](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html).

[← Capítulo 04](04-condiciones-uniones-null-y-estrechamiento.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 06](06-objetos-e-interfaces.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.
