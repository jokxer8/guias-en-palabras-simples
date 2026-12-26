# 06 · Objetos e interfaces

[← Capítulo 05](05-funciones-y-retorno.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Clases y composición

**Meta:** Definir una estructura de datos y usarla como entrada de una función.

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

![Interfaz Producto define nombre, unidades y precio; un objeto cumple esos tipos y la función total devuelve 12.](../assets/mapa-06.svg)

### ¿Cómo?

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

### ¿Cuándo usarlo?

Cuando varios datos describen una misma cosa y necesitas mantener coherencia al pasar la información entre funciones.

### Práctica

Una agenda tiene tareas con título, minutos estimados y un estado de realización. Diseña la interfaz Tarea y una función que devuelva los minutos pendientes de una tarea: si ya se realizó, devuelve 0; si no, devuelve los minutos previstos. Comprueba una tarea Leer de 20 minutos sin realizar y realizada, y Revisar de 10 minutos sin realizar.

[Ver pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial. Doce comprobaciones equivalentes de resultados JavaScript en V8 aislado entre los dos capítulos; las 12 pasaron. Compilación TypeScript, diagnósticos estáticos y Playground pendientes.

Fuentes: [Tipos de objetos](https://www.typescriptlang.org/docs/handbook/2/objects.html) · [Tipos cotidianos](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html).

[← Capítulo 05](05-funciones-y-retorno.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Clases y composición
