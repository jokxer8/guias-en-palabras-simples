# 18 · Prácticas avanzadas

[← Capítulo 17](17-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Fin del recorrido editorial** · [Volver a la portada](../README.md)

**Meta:** Entregar una regla comprobable con contrato, diagnóstico de tipos y pruebas de comportamiento separadas.

### Antes de continuar

Retoma [interfaces](06-objetos-e-interfaces.md), [clases](07-clases-y-composicion.md), [genéricos](08-genericos.md), [módulos](10-modulos.md) y [pruebas](15-depuracion-y-pruebas.md). Resuelve en una carpeta de práctica; si falta entorno, documenta tus predicciones sin afirmar ejecución.

## Antes de escribir

Un sistema de reservas admite de 1 a 4 plazas, inclusive. Un número bien tipado puede violar la regla; una compilación correcta no demuestra el resultado. Reutiliza `===`, `&&` y `throw new Error(...)` de 15. Una prueba compara el resultado obtenido con el esperado y termina si difieren. El módulo de 10 separa funciones de sus consumidores; cuando uses dos archivos, importa la función como ya hiciste allí. Compila con el proyecto estricto y noEmitOnError de 11 si disponible; una salida vieja no cuenta.

## Del ejemplo a una hipótesis

**Predice primero:** Predice salidas de 0,1,2,4,5; decide si la variante n<4 supera las cinco pruebas.

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~typescript
function permite(n: number): boolean { return n >= 1 && n <= 4; }
console.log(permite(0), permite(1), permite(2), permite(4), permite(5));
~~~

false true true true false. n<4 pierde 4; la prueba interior 2 detectaría una regla que solo acepta extremos. Restaura <=. El contrato number no valida números enteros; los retos declaran entradas enteras.

![Prácticas avanzadas: Contrato — Tipo y entrada · Prueba — Límites y cero · Entrega — Regla restaurada](../assets/mapa-18.svg)

</details>

### Prácticas independientes

Anota predicción y razonamiento antes de consultar ayuda; registra ejecución real o pendiente.

#### 1 · Fácil

**Comprueba contrato.** Exporta función acepta(n:number):boolean de un módulo; acepta enteros 2–6 inclusive. Importa en un consumidor y comprueba 1,2,4,6,7. En copia aislada cambia <=6 por <6 y agrega llamada acepta('4') en otra copia.

**Aceptación:** Entrega resultados, prueba que detecta mutación y diagnóstico estático o su estado pendiente; no uses salida anterior.

#### 2 · Intermedia

**Diagnostica dos capas.** Una dependencia local JavaScript, según 12, devuelve n*3 y su declaración .d.ts promete number. Escribe función estimar(n:number):number que la usa; prueba 0,2,5. En copia cambia solo implementación a n*2; sin cambiar declaración.

**Aceptación:** Entrega resultados previstos, identifica qué capa se rompió y comprueba después de restaurar. No cambies el tipo para ocultar el fallo.

#### 3 · Difícil

**Informe de validación.** Define interfaz Pedido {cantidad:number|null; precio:number}. El conjunto de entradas del ejercicio contiene solo cantidades enteras o null y precios enteros no negativos. Una función devuelve number|null: si cantidad es null devuelve null; si está entre 0 y 5 multiplica cantidad por precio; fuera del rango devuelve null. No es un validador de números fraccionarios ni datos externos. Prueba precio 3 con cantidades null,-1,0,2,5,6 y precio 4 cantidad 2; añade prueba de cambio de pedido sin modificación. Muta primero a !cantidad y por separado a cantidad<5.

**Aceptación:** Entrega función, tabla de 7 casos, dos fallos detectados, restauración, estado de compilación y explicación de por qué 0 y null no coinciden.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: identifica qué caso revela cada defecto y qué evidencia falta.
- 24 h: regla acepta 0–3 inclusivos; prueba -1,0,2,3,4.
- 7 días: precio4; cantidad null,0,3,5,6; usa contrato Pedido.
- 30 días: dependencia doble de n, declaración number; detecta variante n+2 con 0,2,4.

[Ver pistas](../practicas/18-pistas.md) · [Rectifica tu solución](../practicas/18-rectifica-tu-solucion.md)

**Cierre editorial de la guía:** conserva el informe y los tres niveles de práctica; no equivale a acreditar competencia profesional. Si fallas una capacidad, retoma el [módulo 4](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4) y rectifica antes de repetir.

**Comprobación editorial 3.2:** [registro de evidencia](../VALIDACION-2027-01-01.md); evaluación de estudiantes pendiente.

Fuentes: [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html) · [Modules](https://www.typescriptlang.org/docs/handbook/2/modules.html) · [Everyday types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html).

[← Capítulo 17](17-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Fin del recorrido editorial** · [Volver a la portada](../README.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
