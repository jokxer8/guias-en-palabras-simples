# 16 · Prácticas fáciles

[← Capítulo 15](15-depuracion-y-pruebas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 17 · Prácticas intermedias](17-practicas-intermedias.md)

**Meta:** Resolver cálculos, listas tipadas y funciones sencillas de forma autónoma.

### Antes de continuar

Repasa [01](01-entorno-y-primer-programa.md) a [05](05-funciones-y-retorno.md). Usa Playground autorizado o papel; registra por separado compilación y salida. No necesitas clases ni genéricos.

## Antes de escribir

Una tienda quiere calcular precios y mostrar cantidades. Recuperamos `const` para un nombre que no reasignaremos, `number` para números, `number[]` para una lista de números; los índices comienzan en 0. Una función recibe parámetros y devuelve un valor con `return`. En una unión `number | null`, null significa ausencia y no cero. El operador === compara sin convertir tipo. Aquí no hay sintaxis nueva: elige herramientas conocidas a partir de una necesidad.

## Del ejemplo a una hipótesis

**Predice primero:** ¿Qué se imprime con lista [3,0,4] al pedir la posición 1? ¿Qué imprime el total de 3 elementos a precio 2?

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~typescript
const lista: number[] = [3, 0, 4];
function importe(cantidad: number, precio: number): number {
    return cantidad * precio;
}
console.log(lista[1]);
console.log(importe(lista[0], 2));
~~~

Se espera 0 y 6. Cambia lista a [0,5,4]: se esperan 5 y 0. Usar posición 0 en vez de 1 devuelve otro valor. Si el editor señala un tipo incompatible, corrígelo y distingue ese diagnóstico de una salida equivocada.

![Prácticas fáciles: Lista — Índice desde 0 · Función — Cantidad × precio · Verifica — Tipo y valor](../assets/mapa-16.svg)

</details>

### Prácticas independientes

Anota predicción y resultado real o pendiente por separado; entrega una solución propia y justifica cómo detectaste errores.

#### 1 · Fácil

Cafetería: cantidades [4,0,7], precio 3. Lee índice 2, calcula su importe y el de índice 1 mediante función. Cambia solo índice 2 a 2.

**Aceptación:** Entrega dos salidas y la explicación del cero.

#### 2 · Intermedia

Crea función estado(n:number|null):string: "sin dato" si null y String(n) en otro caso. Prueba 0,null,9.

**Aceptación:** Entrega tres salidas y distingue un número ausente de uno válido.

#### 3 · Difícil

Un envío cobra 7 pesos por pieza. Define una función numérica y calcula pedidos de 2 y 5 piezas y total; cambia segundo pedido a 0. Explica qué problema habría con recibir "5" como string.

**Aceptación:** Entrega llamadas independientes y predicción del diagnóstico, sin forzar conversión.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica un fallo que puedas detectar con los datos.
- 24 h: Lee índice 1 de [8,0,2], multiplica por 4.
- 7 días: Repite estado para null,0,3.
- 30 días: Un puesto cobra 2 por hoja; crea función y combina dos pedidos, 0 y 6. ¿Qué dato prueba el límite?

[Ver pistas](../practicas/16-pistas.md) · [Rectifica tu solución](../practicas/16-rectifica-tu-solucion.md)

**Práctica final fácil:** revisión de los capítulos 01–05; no abre otro módulo. Registra tus resultados antes de avanzar a [17](17-practicas-intermedias.md). Retoma la [evaluación del módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) si fallan fundamentos.

**Comprobación editorial 3.2:** [registro de evidencia](../VALIDACION-2026-12-31.md); evaluación de estudiantes pendiente.

Fuentes: [Tipos básicos](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) · [Funciones](https://www.typescriptlang.org/docs/handbook/2/functions.html).

[← Capítulo 15](15-depuracion-y-pruebas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 17 · Prácticas intermedias](17-practicas-intermedias.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
