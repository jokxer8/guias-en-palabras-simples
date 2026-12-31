# 14 · Decoradores y mixins

[← Capítulo 13](13-compilacion-y-panorama-web.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 15 · Depuración y pruebas](15-depuracion-y-pruebas.md)

**Meta:** Distinguir un comportamiento añadido a una clase de un decorador que envuelve un método.

### Antes de continuar

Repasa [clases y composición](07-clases-y-composicion.md), [funciones](05-funciones-y-retorno.md) y [genéricos](08-genericos.md). Un entorno con TypeScript 5 o posterior permite comprobar el panorama moderno; Node sin compilador no acredita tipos ni decoradores.

## Antes de escribir

Una biblioteca quiere que sus fichas sigan calculando préstamos pendientes y que algunas puedan mostrar una etiqueta visible. Un mixin es una forma de combinar comportamientos de clase. Mostraremos la versión pequeña: una función devuelve una clase que amplía una base conocida, sin exigir el tipo constructor genérico del patrón completo. `extends` hereda el comportamiento; en una expresión `return class extends Ficha { ... }` se devuelve una clase anónima que puede guardarse en una constante. `new ConEtiqueta(3)` construye una instancia con el constructor heredado. `this` señala el objeto actual y una propiedad evita compartir un valor global. La declaración `pendientes: number` indica el tipo; el constructor recibe n y guarda su valor en `this.pendientes`.

Un decorador moderno es una función aplicada con `@nombre` en una declaración de clase o miembro. En TypeScript 5+, para un método recibe el método original y un objeto de contexto; puede devolver un método sustituto (o no devolverlo). No es un comentario. Para un método numérico, un envoltorio podría llamar al original una vez y multiplicar su retorno por dos; eso altera el comportamiento, por lo tanto exige pruebas. Los decoradores experimentales antiguos usan otra convención de argumentos (target, clave y descriptor en métodos) con `experimentalDecorators`; no mezcles las dos. El ejemplo obligatorio no emplea @ porque queremos comprobar primero la combinación y el cálculo. Más abajo hay una lectura opcional de un decorador moderno de método; el patrón genérico completo queda en las fuentes oficiales.

**Por qué y para qué:** un comportamiento añadido puede reutilizarse sin repetir la lógica de la clase base. No confundas decorar visualmente una etiqueta con reemplazar un método; ni uses un decorador para ocultar una regla de negocio.

## Del ejemplo a una hipótesis

**Predice primero:** ¿Qué devuelve cada instancia si una ficha común empieza con 4 y otra con etiqueta empieza con 9? ¿La clase añadida cambia el cálculo base?

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~typescript
class Ficha {
    pendientes: number;
    constructor(n: number) { this.pendientes = n; }
    total(): number { return this.pendientes; }
}
function conEtiqueta() {
    return class extends Ficha {
        etiqueta(): string { return "Pendientes: " + String(this.total()); }
    };
}
const ConEtiqueta = conEtiqueta();
const a = new Ficha(4);
const b = new ConEtiqueta(9);
console.log(a.total());
console.log(b.total());
console.log(b.etiqueta());
~~~

Salida prevista: 4, 9 y Pendientes: 9. Cambia 9 por 0 y verifica que total y etiqueta indican 0. Si etiqueta escribe una constante, el caso cero detecta que no usa la instancia. Restaura el valor inicial, prueba otra instancia y compara. Si aparece que etiqueta no existe en Ficha, elige explícitamente la clase con comportamiento añadido, no desactives comprobación. Una clase normal y composición son preferibles si una ampliación no se reutiliza; el mixin evita repetir una capacidad, el decorador modifica o registra una declaración según su contrato.

![Decoradores y mixins: Ficha — Regla base · Clase ampliada — Añade etiqueta · Decorador — Envuelve método](../assets/mapa-14.svg)

</details>


### Profundización opcional: un decorador moderno

Solo para leer tras comprobar el mixin. Este ejemplo usa TypeScript 5 o posterior en un archivo aparte, sin `experimentalDecorators`. El contrato `(this: Medidor) => number` describe un método que usa un objeto Medidor como receptor y retorna un número. `ClassMethodDecoratorContext<Medidor, ...>` es el tipo del contexto que proporciona TypeScript al decorar el método. El prefijo _ en `_contexto` indica aquí que no usamos ese parámetro. `original.call(this)` invoca el método original conservando el objeto que lo llamó; la función devuelta duplica el número. `@duplicar` aplica el envoltorio a la declaración inmediatamente siguiente. Predice primero el resultado con 3 y después con 0: el cero por sí solo no distingue el método original del decorado.

~~~typescript
function duplicar(
    original: (this: Medidor) => number,
    _contexto: ClassMethodDecoratorContext<Medidor, (this: Medidor) => number>
) {
    return function(this: Medidor): number {
        return original.call(this) * 2;
    };
}
class Medidor {
    unidades: number;
    constructor(n: number) { this.unidades = n; }
    @duplicar
    total(): number { return this.unidades; }
}
console.log(new Medidor(3).total());
console.log(new Medidor(0).total());
~~~

Los resultados previstos son 6 y 0. Sin el decorador serían 3 y 0. Este fragmento es una lectura de contrato: su compilación y ejecución siguen pendientes. No se requiere para resolver los retos de esta lección.

### Prácticas independientes

Anota predicción antes de consultar ayuda; entrega una traza con datos, decisiones, pruebas y limitaciones.

#### 1 · Fácil

Usa Ficha y ConEtiqueta del ejemplo. Crea a con 12, b con 3, c con 0 de la clase ampliada. Muestra sus totales y las dos etiquetas.

**Aceptación:** Verifica que cada instancia conserve su dato, incluido cero.

#### 2 · Intermedia

Cambia el texto de etiqueta a "Libros: " sin cambiar total(). Usa dos fichas ampliadas de 2 y 8; compara con Ficha(2).

**Aceptación:** Separa presentación y regla base; prueba que cambiar etiqueta no altera totales.

#### 3 · Difícil

Razonamiento sin @: método original de una ficha retorna n; un decorador conceptual lo reemplaza por una función que retorna el doble, mientras el mixin solo agrega una etiqueta basada en total. Compara entradas 0, 5 y 8 para ambos diseños. Decide cuál usar si no debe cambiar el total.

**Aceptación:** Explica qué método conserva la regla y qué prueba detecta cambiar la regla por error.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: identifica un defecto que tus datos detectan y cómo restauraste la condición.
- 24 h: ConEtiqueta(7), Ficha(1); predice total y etiqueta disponible.
- 7 días: cambia texto a "Tareas: " y usa 0,4; demuestra que total no cambia.
- 30 días: decorador hipotético suma 1 al resultado original; compara 0,3 y decide si sirve para una simple etiqueta.

[Ver pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Módulo 4:** al terminar 15, accede a la [evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4). Resuelve tus repasos individuales desde ahora; el reloj del módulo comienza al cerrarlo.

**Comprobación editorial 3.2:** consulta [evidencia de la tanda](../VALIDACION-2026-12-30.md) para distinguir diseño, pruebas y límites; validación con estudiantes pendiente.

Fuentes: [mixins](https://www.typescriptlang.org/docs/handbook/mixins.html) · [decoradores modernos](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html#decorators) · [decoradores históricos](https://www.typescriptlang.org/docs/handbook/decorators.html).

[← Capítulo 13](13-compilacion-y-panorama-web.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 15 · Depuración y pruebas](15-depuracion-y-pruebas.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) para el módulo.
