# 06 · Objetos e interfaces

[← Capítulo 05](05-funciones-y-retorno.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Definir una estructura de datos y usarla como entrada de una función.


### Antes de continuar

**Requisitos:** Editor/Playground oficial con comprobación estricta o `tsc --strict --noEmitOnError` y Node para ejecutar el JavaScript nuevo. Node por sí solo no certifica tipos.

**Recupera sin mirar:** Recuerda parámetros y valor de retorno; distingue el nombre de una variable de su tipo. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** `interface` describe propiedades; el objeto concreto usa `clave: valor`.

## Antes de escribir: una ficha con varios datos relacionados

Una papelería necesita guardar el nombre de un producto, cuántas unidades tiene y el precio por unidad. Una variable por cada dato haría difícil distinguir productos al añadir más fichas.

- Un **objeto** reúne propiedades (datos con nombre). En `{ nombre: "Papel", unidades: 4, precio: 3 }` las llaves delimitan el objeto, los dos puntos separan cada nombre de su valor, las comas separan propiedades y las comillas indican texto.
- Una **interfaz** describe qué propiedades y tipos debe tener un objeto. `interface Producto { ... }` inicia esa descripción; los puntos suspensivos son solo un marcador explicativo, no se escriben. Dentro, `nombre: string;` indica una propiedad textual obligatoria, `unidades: number;` y `precio: number;` indican números. El punto y coma separa definiciones. Las interfaces sirven para comprobar tipos; desaparecen del JavaScript generado.
- `const papel: Producto = ...` declara una variable con la estructura descrita; `=` le asigna un objeto. El punto accede a una propiedad: `papel.unidades`. No es una llamada porque no lleva paréntesis.
- Retomamos `function`, `return`, los tipos de parámetros, `*` para multiplicar y `console.log()` para mostrar. Para una propiedad de estado usaremos el tipo `boolean` con valores `true` (verdadero) y `false` (falso), sin comillas; recuerda `if` y sus bloques.

### ¿Por qué?

Una estructura común permite comprobar que cada nueva ficha tenga los datos que el programa necesita.

### ¿Para qué?

Relacionar datos de una misma entidad y aceptar el objeto entero como parámetro.

## Del ejemplo a una hipótesis

**Predice primero:** Una ficha tiene cuatro unidades a tres pesos; predice importe e identifica propiedades. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1.** Anticipa el valor de cuatro unidades a tres pesos. En el Playground con Strict activo, escribe:

~~~typescript
interface Producto {
    nombre: string;
    unidades: number;
    precio: number;
}
function total(p: Producto): number {
    return p.unidades * p.precio;
}
const papel: Producto = { nombre: "Papel", unidades: 4, precio: 3 };
console.log(papel.nombre);
console.log(total(papel));
~~~

Esperas Papel y 12. El parámetro p recibe la ficha completa. En local guarda `producto.ts`; compila con `tsc --strict --noEmitOnError producto.ts` y ejecuta `node producto.js` únicamente si la compilación tiene éxito.

**2.** Cambia unidades a 0: espera 0. Luego prueba otro objeto con nombre Lápiz, unidades 2 y precio 5: espera 10.

**3.** Prueba quitar la propiedad precio temporalmente. El compilador debe señalar que falta una propiedad obligatoria. Restáurala y prueba cambiar el precio a texto; debe señalar incompatibilidad. Una interfaz no comprueba por sí sola datos recibidos desde un archivo o internet durante la ejecución. No la confundas con una validación de datos externos.


![Interfaz Producto define nombre, unidades y precio; un objeto cumple esos tipos y la función total devuelve 12.](../assets/mapa-06.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando varios datos describen una misma cosa y necesitas mantener coherencia al pasar la información entre funciones.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Define `Material` con nombre y cantidad; crea «Tiza», 3 y muestra la cantidad.

**Aceptación:** Define interfaz y objeto compatibles; accede desde el objeto a la cantidad registrada.

#### 2 · Intermedia — transferencia

Una agenda tiene tareas con título, minutos estimados y un estado de realización. Diseña la interfaz Tarea y una función que devuelva los minutos pendientes de una tarea: si ya se realizó, devuelve 0; si no, devuelve los minutos previstos. Comprueba una tarea Leer de 20 minutos sin realizar y realizada, y Revisar de 10 minutos sin realizar.

**Aceptación:** Comprueba minutos para los tres estados de tareas, con resultado numérico y sin modificar la ficha original.

#### 3 · Difícil — creación y diagnóstico

Crea una ficha de préstamo con título, días y devuelto; devuelve días pendientes (0 si devuelto). Prueba 5 no devuelto, 5 devuelto y 0 no devuelto.

**Incidencia sin causa revelada:** La ficha dice días como texto y el compilador protesta. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Prueba préstamo pendiente, devuelto y duración cero; registra el diagnóstico del tipo erróneo por compilador y conserva la regla en una función.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba no muta ficha al calcular minutos/días pendientes. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Crea Material «Papel»,5 y muestra cantidad.
- En 7 días: Ficha Revisar de 10 minutos realizada y pendiente; ficha Leer de 15 pendiente, calcula sin mutar.
- En 30 días: Préstamo con 6 días no devuelto, 6 devuelto y 0 días no devuelto; prueba días de tipo texto y comprueba diagnóstico.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial. Doce comprobaciones equivalentes de resultados JavaScript en V8 aislado entre los dos capítulos; las 12 pasaron. Compilación TypeScript, diagnósticos estáticos y Playground pendientes.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Tipos de objetos](https://www.typescriptlang.org/docs/handbook/2/objects.html) · [Tipos cotidianos](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html).

[← Capítulo 05](05-funciones-y-retorno.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 07](07-clases-y-composicion.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.
