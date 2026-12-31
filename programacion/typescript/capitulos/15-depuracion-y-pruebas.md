# 15 · Depuración y pruebas

[← Capítulo 14](14-decoradores-y-mixins.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 16 · Prácticas fáciles](16-practicas-faciles.md)

**Meta:** Distinguir error de tipo y de comportamiento, diseñar pruebas discriminantes y recuperar una ejecución correcta.

### Antes de continuar

Retoma [condiciones](04-condiciones-uniones-null-y-estrechamiento.md), [funciones](05-funciones-y-retorno.md) y [compilación](11-configuracion-tsc-y-tsconfig-estricto.md). Usa un archivo aislado en Playground o tsc disponible; no instales herramientas.

## Antes de escribir

Un servicio permite recoger un pedido de hasta 6 paquetes, incluido 6. Este laboratorio usa únicamente cantidades enteras (el tipo number no garantiza integridad por sí solo). El compilador comprueba contratos de tipos antes de ejecutar; un programa de tipo correcto puede seguir aceptando 7 por error. La prueba de comportamiento compara lo que devuelve la función con lo que exige la regla. `===` compara valor y tipo, `!==` expresa desigualdad estricta; `throw new Error("mensaje")` crea y lanza un error que interrumpe la ejecución del script si no se captura. `: void` indica que la función no devuelve un valor útil. La prueba da un mensaje identificable, no modifica la regla. Cero no es ausencia.

Depurar es revisar el error, localizar una condición y verificar un caso mínimo. Un punto de interrupción en el editor permite observar los valores de variables antes de avanzar; no corrige por sí mismo. El análisis estático de estilo (por ejemplo lint) no sustituye las pruebas. TSLint es histórico; no lo instales ni conviertas advertencias en éxito de compilación. En un proyecto local usa el tsconfig estricto de 11 con noEmitOnError; nunca ejecutes un JavaScript viejo después de un fallo.

## Del ejemplo a una hipótesis

**Predice primero:** Predice resultados para 0,1,3,6,7 y qué prueba fallaría con n < 6 en lugar de n <= 6.

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~typescript
function admite(n: number): boolean {
    return n >= 1 && n <= 6;
}
function comprobar(actual: boolean, esperado: boolean, caso: string): void {
    if (actual !== esperado) {
        throw new Error(caso);
    }
}
comprobar(admite(0), false, "mínimo inferior");
comprobar(admite(1), true, "mínimo");
comprobar(admite(3), true, "interior");
comprobar(admite(6), true, "máximo");
comprobar(admite(7), false, "máximo superior");
console.log("pruebas correctas");
~~~

Se espera false,true,true,true,false y mensaje final. Con <6 falla máximo, restaura <= y comprueba. Una llamada admite("6") incumple el contrato number; si el compilador la diagnostica, no ejecutes un archivo de salida antiguo. Un intérprete que elimina tipos podría ejecutarla; eso no demuestra tipos correctos.

![Depuración y pruebas: Contrato — Tipo number · Pruebas — 0, 1, 3, 6, 7 · Rectifica — Restaurar regla](../assets/mapa-15.svg)

</details>

### Prácticas independientes

Anota predicción y resultado real o pendiente por separado; entrega una solución propia y justifica cómo detectaste errores.

#### 1 · Fácil

Una función acepta de 2 a 5 libros inclusive. Escribe una función que devuelva boolean y comprueba 1,2,4,5,6. Sustituye solo >= por >.

**Aceptación:** Entrega tabla y mensaje de prueba que detecta la omisión.

#### 2 · Intermedia

Un cálculo devuelve el doble de n:number. Predice salida para 0,3,8 y resultado de comparar con una variante que devuelve n. Razona qué ocurre si pasas "3" con compilación estricta.

**Aceptación:** Distingue diagnóstico de tipo, prueba de valor, ejecución pendiente.

#### 3 · Difícil

Un selector devuelve "sin dato" si n===null, si no devuelve String(n). Una variante usa if (!n). Compara null,0,5. Diseña prueba que no acepte la variante y decide qué hacer si tsc informa error aunque Node muestra texto.

**Aceptación:** Entrega diferencias, explica riesgo de salida anterior y confirma entorno.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica un fallo que puedas detectar con los datos.
- 24 h: Admite 1 a 3; comprueba 0,1,2,3,4.
- 7 días: Compara n+2 y n*2 para 0,2,4; detecta coincidencia accidental.
- 30 días: Clasifica 0, null y 8 y decide cómo probar tipo y comportamiento por separado.

[Ver pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Cierre del módulo 4 (13–15):** [Evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4) · [Pistas](../practicas/EVALUACIONES-PISTAS.md#modulo-4) · [Rectificación](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-4) · [Refuerzo desde 13](13-compilacion-y-panorama-web.md) · [Continuación recomendada](16-practicas-faciles.md). Demuestra la combinación de los capítulos 13–15 sin clave; se permite documentación oficial. Si fallas un esencial, refuerza y reintenta. Consulta la rúbrica de 100 puntos.

**Comprobación editorial 3.2:** [registro de evidencia](../VALIDACION-2026-12-31.md); evaluación de estudiantes pendiente.

Fuentes: [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html) · [tipos cotidianos](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) · [TypeScript en Node](https://nodejs.org/docs/latest-v24.x/api/typescript.html).

[← Capítulo 14](14-decoradores-y-mixins.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 16 · Prácticas fáciles](16-practicas-faciles.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
