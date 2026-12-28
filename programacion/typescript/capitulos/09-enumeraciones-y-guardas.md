# 09 · Enumeraciones y guardas

[← Capítulo 08](08-genericos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 10 →](10-modulos.md)

**Meta:** Representar estados permitidos y distinguir un dato ausente de un estado válido.

### Antes de continuar

**Requisitos:** Retoma [tipos básicos](02-variables-y-tipos-basicos.md), [uniones y estrechamiento](04-condiciones-uniones-null-y-estrechamiento.md) y [funciones](05-funciones-y-retorno.md). Playground oficial con Strict activo o entorno tsc de la guía. Recupera los pasos del [capítulo 01](01-entorno-y-primer-programa.md): --strict activa comprobaciones estrictas; --noEmitOnError impide emitir JS nuevo con errores.

**Recupera sin mirar:** Explica qué cambia entre null, cero y un texto vacío. Escribe una función que reciba number | null y mencione explícitamente cuándo falta el número.

## Antes de escribir

Un paquete puede estar recibido, en tránsito o entregado. Si cada programador escribe esos estados de manera diferente, una pantalla puede tratar un paquete enviado como desconocido.

- Una enumeración con `enum` define nombres para opciones de un conjunto. `enum Estado { Recibido = "recibido", Enviado = "enviado" }` tiene dos miembros con valores de texto. El nombre Estado.Recibido accede al miembro; el punto no significa decimal. La coma separa miembros y = asigna su valor. Las enumeraciones de TypeScript pueden generar código JavaScript; no todas son solo anotaciones eliminadas.
- Una unión de tipos con `|` admite alternativas: `Estado | null` permite un estado conocido o ausencia. `null` representa aquí que no hay registro. Si tu dato proviene de una API o de texto libre, no supongas que pertenecerá a Estado.
- Una guarda es una comprobación que permite al compilador estrechar un tipo. `dato === null` pregunta por igualdad estricta; `if` ejecuta su bloque cuando da true. Un return termina la función; después de retornar del caso null, TypeScript sabe que continúa con Estado.
- `||` significa «o»: `a === "uno" || a === "dos"` es verdadera si alguna comparación lo es. Para texto libre, podemos comparar exactamente cada valor permitido y devolver un mensaje de rechazo. No uses una afirmación de tipo para fingir que la comprobación ya ocurrió.
- Una guarda personalizada puede expresar un predicado: `function esTexto(dato: string | null): dato is string { return dato !== null; }` indica que, si devuelve true, dato es string. `is` dentro del tipo de retorno expresa esa relación; `!==` es desigualdad estricta. La función debe probar realmente lo prometido. En este capítulo no necesitamos predicados para reconocer cada estado; una guarda directa será suficiente.


### ¿Por qué y para qué?

Los estados nombrados reducen errores de escritura y dan significado a las decisiones. La comprobación explícita evita aceptar datos externos solo porque parecen texto válido.

## Del ejemplo a una hipótesis

**Predice primero:** Qué mensaje debería devolver un paquete recibido, uno entregado y una ficha sin estado? Escribe los tres resultados antes de ejecutar.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

Crea `estados.ts`:

~~~typescript
enum Estado {
    Recibido = "recibido",
    Enviado = "enviado",
    Entregado = "entregado"
}
function describir(estado: Estado | null): string {
    if (estado === null) {
        return "sin registro";
    }
    if (estado === Estado.Entregado) {
        return "cerrado";
    }
    return "en seguimiento";
}
console.log(describir(Estado.Recibido));
console.log(describir(Estado.Enviado));
console.log(describir(Estado.Entregado));
console.log(describir(null));
~~~

Primero distinguimos ausencia, luego el estado que cierra el seguimiento. Las salidas previstas son en seguimiento, en seguimiento, cerrado y sin registro. Si omites el caso Entregado, el tercer dato detecta el defecto.

En Playground verifica el JavaScript generado y su consola, o en carpeta de práctica nueva `tsc --strict --noEmitOnError estados.ts` y `node estados.js` solo si tsc termina correctamente. Prueba aparte `describir("cancelado")`: el tipo no permite ese valor; no ejecutes JS antiguo si falla la compilación. Para valores que llegan como texto, compara los miembros de forma explícita: `"enviado" === Estado.Enviado` da true; eso es una comparación de ejecución, no una conversión automática a Estado.

Cambia la decisión para que recibido diga "en espera" y enviado conserve "en seguimiento". Haz predicción para los cuatro casos y verifica que ausencia y entrega no cambian.

![Entrada Estado o texto puede estar ausente; Guarda Comparar valores sin fingir el tipo; Decisión Retorno correcto validar cada caso](../assets/mapa-09.svg)

</details>

### ¿Cuándo usarlo?

Una enumeración sirve cuando se conoce un conjunto finito de estados. Para texto libre o datos que llegan del exterior, verifica los valores; no trates la anotación como garantía de ejecución.

### Prácticas independientes

Usa datos ficticios, anota tu predicción y conserva código o traza y resultado. Resuelve sin ver las ayudas primero; si no hay entorno, marca ejecución pendiente.

#### 1 · Fácil — catálogo de opciones

Declara enum Luz con Rojo="rojo", Verde="verde" y Amarillo="amarillo". Escribe una función que indique "pase" solo para Verde, "deténgase" en Rojo y "prepare" en Amarillo. Prueba los tres miembros y una llamada incompatible por separado.

**Aceptación:** Comprueba las tres ramas y registra diagnóstico estático o pendiente para la llamada con texto "violeta".

#### 2 · Intermedia — ausente o existente

Un nivel de inventario admite enum Nivel { Bajo="bajo", Medio="medio", Alto="alto" } o null. Devuelve "pedir" solo para Bajo, "sin lectura" para null y "esperar" en los otros casos. Entrega función y tabla de cuatro llamadas.

**Aceptación:** No clasifiques ausencia como bajo; comprueba también Medio, no únicamente extremos.

#### 3 · Difícil — validar texto de entrada

Una máquina transmite string | null: "paro", "marcha", "pausa", "desconocido", "", null. Declara enum Modo con los tres modos legítimos y escribe una función que devuelva "sin dato" para null, el texto recibido para un modo permitido y "rechazado" en otro caso. Usa comparaciones con miembros, no afirmaciones de tipo. Explica por qué una regla que admite cualquier texto de longitud positiva es defectuosa.

**Aceptación:** Cada entrada prevista se clasifica por pertenencia exacta; prueba modo intermedio, vacío, ausente y un texto desconocido no vacío.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica tu decisión, registra cualquier síntoma y el caso que lo detecta.
- En 24 h: Define enum Acceso con Abierto y Cerrado; devuelve "abierto" o "cerrado" según el miembro y "sin registro" para null.
- En 7 días: Define enum Prestamo con Prestado, Vencido y Devuelto; retorna "vigente", "aviso" y "cerrado", respectivamente, o "sin registro" para null. Prueba los cuatro casos.
- En 30 días: Un formulario recibe "sí", "no", "tal vez", "", null: admite y devuelve únicamente los dos primeros valores exactos; devuelve "rechazado" para otros textos y "sin dato" para null. Justifica las comparaciones que harías.

[Ver pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Comprobación editorial 3.2:** ejercicio y contrapruebas de diseño revisadas. Sintaxis contrastada con documentación oficial; ver registro de alcance técnico separado en [VALIDACION-2026-12-28](../VALIDACION-2026-12-28.md). Compilación tsc y diagnósticos estáticos pendientes. Validación pedagógica con estudiantes pendiente.

Fuentes: [Enumeraciones](https://www.typescriptlang.org/docs/handbook/enums.html) · [Estrechamiento y predicados](https://www.typescriptlang.org/docs/handbook/2/narrowing.html).

[← Capítulo 08](08-genericos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 10 →](10-modulos.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta entorno, registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) se usa al cerrar módulo, no para esta lectura.
