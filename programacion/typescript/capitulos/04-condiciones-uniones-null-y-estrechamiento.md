# 04 · Condiciones, uniones, null y estrechamiento

[← Capítulo 03](03-arrays-tuplas-y-literales.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Tratar casos de tipos alternativos y datos ausentes.


### Antes de continuar

**Requisitos:** Editor/Playground oficial con comprobación estricta o `tsc --strict --noEmitOnError` y Node para ejecutar el JavaScript nuevo. Node por sí solo no certifica tipos.

**Recupera sin mirar:** Recupera `boolean`, `number`, texto, cero y el significado de una unión. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Distingue ausencia, número y texto antes de calcular. Puedes comprobar null primero o comprobar el tipo de número primero; lo importante es que las ramas no confundan cero con ausencia.

## Antes de escribir: no todos los datos permiten calcular

En un registro de pedidos una cantidad puede ser un número, el texto "Pendiente" o un valor ausente. No queremos multiplicar un texto ni interpretar la ausencia como cero.

- Una **unión de tipos** permite alternativas. La barra vertical `|` entre tipos significa uno u otro; `number | string | null` permite números, texto o el valor especial `null` (ausencia explícita). No lleva comillas.
- Una **condición** es una expresión verdadera o falsa. `===` comprueba igualdad estricta sin convertir tipos; no es `=`, que asigna. `typeof` pregunta la clase de un valor en ejecución y devuelve texto; compararlo con `"number"` permite reconocer números.
- `if (condición) { ... }` ejecuta las instrucciones entre llaves si la condición es verdadera. Los paréntesis contienen la condición; las llaves delimitan el bloque. `else if` comprueba otra condición si la anterior fue falsa; `else` maneja los casos restantes. Los puntos suspensivos de la descripción son solo un marcador, no se escriben. Si la regla necesita una comparación numérica adicional, `<` significa menor que: `3 < 3` es falso, `2 < 3` es verdadero. Haz la comparación dentro de la rama que ya sabe que el dato es un número.
- El **estrechamiento** es el refinamiento que realiza TypeScript cuando una condición descarta alternativas. Tras comprobar `typeof dato === "number"`, el bloque numérico puede usar el dato como número.
- Utilizaremos `let` para cambiar un valor entre pruebas, `*` para multiplicar dos números y `console.log()` para mostrar el resultado. Las comillas indican texto; los dos puntos anotan tipos; el punto y coma termina las instrucciones.

### ¿Por qué?

Así puedes conservar casos distintos sin confundirlos ni desactivar la comprobación de tipos.

### ¿Para qué?

Para presentar un resultado que refleje qué información tienes y calcular solo cuando procede.

## Del ejemplo a una hipótesis

**Predice primero:** Tres unidades valen cinco pesos cada una; compara los casos número, texto y null. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1.** En el Playground activa la opción Strict (comprobación estricta) o, como mínimo, strictNullChecks (verifica valores nulos). En local guarda el archivo como `pedido.ts`; `tsc --strict --noEmitOnError pedido.ts` activa comprobaciones estrictas e impide generar un JavaScript nuevo con errores.

**2.** Para 3 unidades a 5 pesos, anticipa el total. Escribe:

~~~typescript
let dato: number | string | null = 3;
if (typeof dato === "number") {
    console.log(dato * 5);
} else if (dato === null) {
    console.log("Sin dato");
} else {
    console.log(dato);
}
~~~

Ejecuta Run o, tras compilar correctamente, `node pedido.js`. Esperas 15.

**3.** Cambia únicamente el valor inicial de dato por `null`, comprueba "Sin dato". Cambia por `"Pendiente"` y comprueba ese texto. Finalmente con 0 esperas 0, no "Sin dato". No necesitas convertir el valor nulo.

**4.** Prueba temporalmente el siguiente ejemplo por separado. El compilador estricto debe señalar que no se puede multiplicar el valor nulo. No lo ejecutes con errores; corrige con las comprobaciones anteriores.

~~~typescript
let dato: number | string | null = null;
console.log(dato * 5);
~~~

El valor específico de una variable puede estrecharse también por su asignación. No uses el mensaje exacto de diagnóstico como única comprobación; puede variar según la versión.


![Dato, comprobación y decisión](../assets/mapa-04.svg)



</details>

### ¿Cuándo usarlo?

Cuando una entrada admite alternativas conocidas, y cada alternativa requiere una respuesta diferente. Una comprobación de tipo no garantiza que un precio sea válido: después podrás aplicar reglas adicionales.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Una lectura `number` o `null` vale 0 o null; escribe una condición que muestre si existe.

**Aceptación:** Distingue explícitamente cero de null y prueba ambas entradas con los mensajes que correspondan.

#### 2 · Intermedia — transferencia

Registra una distancia en kilómetros como número, "No recorrida" o null. Si es número muestra el doble; si es null muestra "Sin registro"; de lo contrario muestra el texto. Comprueba 6, 0, null y "No recorrida".

**Aceptación:** Prueba los cuatro casos de distancia; muestra qué rama se activa en cada uno sin aplicar aritmética a texto o null.

#### 3 · Difícil — creación y diagnóstico

Un contador acepta número, «cerrado» o null: suma 5 solo a números, deja texto y distingue ausencia. Prueba 0, 8, cerrado, null.

**Incidencia sin causa revelada:** el siguiente programa muestra «Sin registro» cuando el dato es 0. Cambia la inicialización para cada caso. Traza qué condición es verdadera primero, explica el síntoma y corrige el comportamiento con un cambio mínimo. No consultes la explicación antes de hacer el contraste.

~~~typescript
let contador: number | string | null = 0;
if (contador === 0) {
    console.log("Sin registro");
} else if (typeof contador === "number") {
    console.log(contador + 5);
} else if (contador === null) {
    console.log("Sin registro");
} else {
    console.log(contador);
}
~~~

**Aceptación:** Entrega cuatro resultados y la condición que selecciona cada uno; demuestra que cero no se confunde con ausencia.


### Comprueba lo aprendido y vuelve a practicar

- Ahora: Distingue el cero numérico, una cadena y null antes de decidir qué operación corresponde. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Comprueba 0 y null con mensajes de existencia.
- En 7 días: Para distancia 3,0,null,"Pendiente", muestra triple solo a número y aviso a null.
- En 30 días: un control de temperatura recibe `null` (sensor sin lectura), texto `"Mantenimiento"`, o una temperatura numérica. Las inferiores a 0 deben mostrar «Bajo cero», las de 0 o más «Lectura disponible», el texto se conserva y null muestra «Sin registro». Usa una decisión numérica dentro de la rama numérica, no conviertas la ausencia en cero. Predice −1, 0, 8, «Mantenimiento» y null; [rectifica](../practicas/04-rectifica-tu-solucion.md#repaso--temperatura) tras comprobar.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Comprobación editorial:** Se cotejó la sintaxis con la documentación oficial de TypeScript. Se ejecutaron comprobaciones equivalentes del comportamiento JavaScript (14 verificaciones de longitudes, sumas y ramas entre ambos capítulos) en un entorno aislado V8. Compilación TypeScript, diagnósticos estáticos y Playground pendientes.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Estrechamiento](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) · [strictNullChecks](https://www.typescriptlang.org/tsconfig/strictNullChecks.html).

[← Capítulo 03](03-arrays-tuplas-y-literales.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

## Antes de pasar al siguiente módulo

Comprueba estas capacidades: Distingue fuente TS, JS y salida; diagnóstico pendiente si no hay tsc; Recalcula y rechaza asignación incompatible; Accede índices, modifica array, literal inválido; Distingue número cero, texto y null.

[Evaluación del módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Rúbrica acumulativa (100 puntos)](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo de este módulo](01-entorno-y-primer-programa.md) · [Rectificación después de intentar](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-1). Intenta sin ayuda; anota pistas o solución consultadas. Puedes continuar libremente, pero si faltan requisitos esenciales vuelve al tramo de refuerzo y repite con sus nuevos datos antes de declarar autonomía.

[Continuar al capítulo 05](05-funciones-y-retorno.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.
