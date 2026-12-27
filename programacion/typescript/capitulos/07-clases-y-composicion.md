# 07 · Clases y composición

[← Capítulo 06](06-objetos-e-interfaces.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Crear clases con datos y comportamiento y relacionar sus objetos mediante composición.


### Antes de continuar

**Requisitos:** Editor/Playground oficial con comprobación estricta o `tsc --strict --noEmitOnError` y Node para ejecutar el JavaScript nuevo. Node por sí solo no certifica tipos.

**Recupera sin mirar:** Recuerda objeto, interfaz, función y propiedades. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** El constructor inicializa una instancia; el método accede a sus propiedades.

## Antes de escribir: objetos que colaboran

Una tienda necesita registrar una tarifa de entrega y calcular el importe total de un pedido. Los datos del pedido y la forma de calcular la entrega son responsabilidades distintas.

- Una **clase** es una definición de cómo construir objetos que reúnen datos y acciones. `class Tarifa { ... }` delimita su contenido entre llaves (los puntos suspensivos son un marcador, no se escriben). Una propiedad declarada como `costo: number;` almacena un número; se inicializa al construir el objeto.
- `constructor(costo: number)` es un bloque especial llamado al crear una instancia de la clase. `this.costo = costo;` copia el valor del parámetro a la propiedad del objeto actual. El punto accede a la propiedad, `=` asigna, y el punto y coma termina la instrucción.
- Un **método** es una función asociada a un objeto. `total(): number` es un método sin parámetros que devuelve un número mediante `return`; no lleva la palabra function. El método accede a sus propios datos usando this.
- `new Tarifa(5)` crea una instancia, pasándole el número 5. `const tarifa = ...` conserva una referencia al objeto; no congela sus propiedades.
- **Composición** significa colaborar mediante objetos: `tarifa: Tarifa;` declara una propiedad cuyo tipo es otra clase. Una clase Pedido recibe una Tarifa en el constructor y puede acceder a sus datos mediante `this.tarifa.costo`. Las comas separan parámetros y argumentos. Retomamos `+`, `*`, anotaciones de tipo con dos puntos y `console.log()`.

### ¿Por qué?

Separar responsabilidades permite reutilizar una tarifa con distintos pedidos sin duplicar el cálculo.

### ¿Para qué?

Entender cómo los objetos conservan datos e incluyen comportamiento organizado.

## Del ejemplo a una hipótesis

**Predice primero:** Tres unidades a ocho pesos más tarifa fija de cinco; predice importe. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1.** Predice el total de tres unidades de 8 pesos con una tarifa fija de 5. En el Playground con Strict activo, escribe:

~~~typescript
class Tarifa {
    costo: number;
    constructor(costo: number) {
        this.costo = costo;
    }
}
class Pedido {
    unidades: number;
    precio: number;
    tarifa: Tarifa;
    constructor(unidades: number, precio: number, tarifa: Tarifa) {
        this.unidades = unidades;
        this.precio = precio;
        this.tarifa = tarifa;
    }
    total(): number {
        return this.unidades * this.precio + this.tarifa.costo;
    }
}
const tarifa = new Tarifa(5);
const pedido = new Pedido(3, 8, tarifa);
console.log(pedido.total());
~~~

Esperas 29. El constructor de Pedido guarda el objeto tarifa; total usa las dos propiedades numéricas y el costo de la tarifa. En local guarda `pedido.ts`; compila con `tsc --strict --noEmitOnError pedido.ts` y ejecuta `node pedido.js` solo si compila.

**2.** Crea un segundo pedido con dos unidades de 9 pesos y reutiliza tarifa: espera 23. Prueba también tarifa de 0: con tres a 8, espera 24.

**3.** Si pasas texto en lugar del número de unidades, la comprobación estática debe advertir la incompatibilidad. Retíralo. Si olvidas inicializar una propiedad, Strict debe avisar; no silencies el diagnóstico. Las anotaciones no sustituyen comprobar números negativos o datos externos durante la ejecución.


![Tarifa: Costo: 5: objeto reutilizable; Pedido: 3 × 8: tiene una tarifa; Método total: 24 + 5 = 29: usa ambos objetos.](../assets/mapa-07.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando cada entidad necesita conservar su estado y realizar operaciones; usa composición cuando una entidad debe colaborar con otra sin ser una variante de ella.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Crea `Tarifa` con precio 4 en constructor y método que devuelve 4 por cada unidad; verifica 3 y 0.

**Aceptación:** Inicializa el precio mediante el constructor; contrasta importe normal y cantidad cero.

#### 2 · Intermedia — transferencia

Un servicio de impresión calcula una factura a partir de una clase TarifaPagina con precio por página y otra clase OrdenImpresion que recibe cantidad y tarifa. Añade un método importe sin parámetros. Prueba 8 páginas a 3 pesos, 0 páginas a 3 y 2 páginas a 7. No copies los campos del pedido: elige los nombres correspondientes al problema.

**Aceptación:** Crea dos clases con responsabilidades separadas; prueba tres órdenes sin duplicar el cálculo del precio.

#### 3 · Difícil — creación y diagnóstico

Una clase `TarifaHora` guarda precio y `Turno` combina duración con tarifa; crea dos turnos con la misma tarifa 8, horas 2 y 0; cambia solo segundo a 3.

**Incidencia sin causa revelada:** Dos turnos dan igual importe aunque tienen horas distintas. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Crea dos instancias que comparten tarifa sin compartir duración; compara ambos importes antes y después del cambio y revisa el acceso a la instancia correcta.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba dos instancias comparten tarifa, no duración. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Crea tarifa 3 y prueba 5 unidades y 0.
- En 7 días: Dos órdenes de 5 páginas a 4 y 0 páginas a 4; tercera de 2 a 9, compón clase tarifa.
- En 30 días: Dos turnos comparten tarifa 6, horas 4 y 0; cambia solo segundo a 2 y compara ambos importes.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial. Siete comprobaciones equivalentes de resultados JavaScript en V8 aislado, todas correctas; no constituyen compilación TypeScript. Compilación, diagnósticos estáticos y Playground pendientes.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Clases, constructores y métodos](https://www.typescriptlang.org/docs/handbook/2/classes.html).

[← Capítulo 06](06-objetos-e-interfaces.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 08](08-genericos.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.
