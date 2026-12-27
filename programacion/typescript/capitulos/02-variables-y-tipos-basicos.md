# 02 · Variables y tipos básicos

[← Capítulo 01](01-entorno-y-primer-programa.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Arrays, tuplas y literales](03-arrays-tuplas-y-literales.md)

**Meta:** Detectar asignaciones incompatibles y calcular un total.


### Antes de continuar

**Requisitos:** Editor/Playground oficial con comprobación estricta o `tsc --strict --noEmitOnError` y Node para ejecutar el JavaScript nuevo. Node por sí solo no certifica tipos.

**Recupera sin mirar:** Qué diferencia existe entre el texto mostrado y el valor almacenado? Recuerda `const` y `console.log`. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Usa `number` para cuentas, `string` para etiquetas; `boolean` para decisiones.

## Antes de escribir: un precio no es un nombre

Una tienda desea mostrar un marcador, calcular cuánto cuestan cuatro unidades de seis pesos y saber si el artículo está disponible. Cada dato tiene una función distinta. Un número admite operaciones; un nombre describe el artículo; un dato de disponibilidad responde verdadero o falso.

- Una **variable** es un nombre asociado a un valor. `const` declara un nombre al que no vamos a asignar otro valor; `let` permite reasignarlo. Hoy utilizaremos `const` y, para cambiar la cantidad, editaremos su valor inicial y volveremos a ejecutar.
- Tras el nombre, los dos puntos `:` introducen una anotación de tipo: `number` para números (enteros o decimales), `string` para texto y `boolean` para verdadero o falso (`true` o `false`, sin comillas). Una anotación no se imprime ni convierte el dato por sí sola.
- `=` asigna el valor situado a la derecha. `*` multiplica y `+` suma números, por ejemplo 2 + 8. Si uno de los dos operandos es texto, JavaScript puede unirlos como texto (`"2" + 8` produce «28» en lugar de 10); la anotación ayuda a evitar esta confusión. El compilador comprobará la compatibilidad de tipos, y JavaScript realizará la cuenta al ejecutar.
- En `console.log()`, estudiada antes, una coma **fuera de las comillas** separa argumentos. Cada argumento es un valor que pasamos a la función. El número no va entre comillas, pero el texto sí. El punto y coma termina cada instrucción.

### ¿Por qué?

Si escribes la cantidad como texto por equivocación, es posible que JavaScript siga ejecutando operaciones con consecuencias inesperadas. TypeScript ayuda a detectar inconsistencias antes.

### ¿Para qué?

Para describir datos básicos, calcular un total y comprobar por separado los tipos y el resultado.

## Del ejemplo a una hipótesis

**Predice primero:** Hay cuatro unidades a seis pesos y disponibilidad true. Predice qué valor y tipo tendrá el total. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1.** Abre el Playground del capítulo 01. Antes de escribir el programa, calcula cuatro veces seis. La disponibilidad será verdadera. El precio, la cantidad y el total deben ser números.

**2.** Escribe primero los cuatro datos iniciales. Con esas líneas aún no hay salida; están definiendo valores.

~~~typescript
const cantidad: number = 4;
const precio: number = 6;
const producto: string = "Marcador";
const disponible: boolean = true;
~~~

**3.** Agrega la cuenta y el mensaje debajo, sin borrar los datos.

~~~typescript
const total: number = cantidad * precio;
console.log(producto, total, disponible);
~~~

Ejecuta Run. Esperas los tres valores `Marcador 24 true` (el formato de presentación puede variar). El JavaScript generado ya no necesita las anotaciones de tipo. En ruta local guarda el conjunto como `inventario.ts`; ejecuta `tsc --noEmitOnError inventario.ts` y, si compila correctamente, `node inventario.js`. La opción `--noEmitOnError` indica que no se debe generar salida nueva si existen errores de compilación.

**4.** En un archivo nuevo prueba un subtotal que sí puede cambiar durante la ejecución. `let` permite reasignar el valor; no vuelvas a poner `let` cuando lo cambies. Si no escribes una anotación, TypeScript puede inferir el tipo a partir del valor inicial, por ejemplo `let bolsas = 3` se infiere como número. Predice las dos salidas antes de ejecutar:

~~~typescript
let bolsas: number = 3;
const precioBolsa: number = 6;
const extra: number = 2;
let subtotal = bolsas * precioBolsa;
console.log(subtotal + extra);
bolsas = 0;
subtotal = bolsas * precioBolsa;
console.log(subtotal + extra);
~~~

**Comprueba después de la predicción:** aparece 20 y luego 2. El cálculo de `subtotal` se repite después de la asignación: modificar `bolsas` no recalcula automáticamente el subtotal anterior.

**5.** Cambia temporalmente `cantidad: number = 4` por `cantidad: number = "4"`. El texto entre comillas no satisface el tipo declarado: el editor debe señalar una incompatibilidad (TS2322). No ejecutes mientras haya errores. Devuelve el valor a 4. Luego edita el valor inicial a 0, predice y comprueba que el total sea 0. No es un error de tipo.


![4 unidades × 6 pesos; number · string · boolean; Marcador · 24 · true.](../assets/mapa-02.svg)



</details>

### ¿Cuándo usarlo?

Cuando un dato tiene una clase conocida y quieres que el editor avise de usos incoherentes. Un tipo numérico no impide cantidades negativas ni comprueba precios reales: las reglas de negocio necesitan otras comprobaciones que veremos después.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Declara un precio de 7, cantidad de 4, nombre «cinta» y disponible true; muestra el importe.

**Aceptación:** Declara los cuatro datos con tipos adecuados; calcula el importe desde las variables y coteja la salida.

#### 2 · Intermedia — transferencia

Crea un programa nuevo para cinco carpetas de ocho pesos, con un nombre de producto y disponibilidad falsa. Predice el total. Luego cambia a dos carpetas y comprueba la diferencia. Intenta asignar texto al precio, observa el diagnóstico y corrígelo antes de ejecutar.

**Aceptación:** Recalcula al cambiar la cantidad y registra el diagnóstico de precio textual con compilador, no con Node solo.

#### 3 · Difícil — creación y diagnóstico

Un puesto registra 3 vasos a 6 y 2 platos a 5; calcula total y cambia solo los vasos a cero, sin duplicar fórmulas.

**Incidencia independiente:** Una prueba de suma del mismo puesto usa los operandos 3 y 6 y muestra «36». El requisito es una suma numérica. Plantea qué dato de origen y qué tipo comprobarías antes de cambiar la expresión; luego crea una prueba mínima con dos operandos numéricos. Verifica también uno de los datos en cero. No hace falta usar otra biblioteca ni modificar el programa principal.

**Aceptación:** Entrega dos subtotales y un total calculados con datos de origen; al cambiar una cantidad a cero, comprueba qué subtotal permanece intacto y qué tipo debe conservarse.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: Recalcula al cambiar una cantidad e identifica la asignación de tipo incompatible. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Declara nombre «pluma», precio 3 y cantidad 6, disponibilidad falsa; calcula total.
- En 7 días: Prueba 4 carpetas de 6 y 0 carpetas; intenta precio "6" como number y registra diagnóstico.
- En 30 días: Con 2 mesas de 9 y 3 sillas de 4, cambia sillas a 0, verifica separado cada subtotal.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Comprobación histórica:** Node.js 24.24.0 con evaluación TypeScript en memoria, sin comprobación de tipos, produjo los cuatro totales esperados (24, 0, 40 y 16). Verificación estática del diagnóstico TS2322, compilación con tsc y Playground pendientes. La eliminación de tipos al ejecutar no equivale a comprobarlos.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Tipos cotidianos](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) · [Conceptos básicos](https://www.typescriptlang.org/docs/handbook/2/basic-types.html) · [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html).

[← Capítulo 01](01-entorno-y-primer-programa.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Arrays, tuplas y literales](03-arrays-tuplas-y-literales.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 03](03-arrays-tuplas-y-literales.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.

La [contraprueba adicional](../../../herramientas/verificar_muestra_auditoria_3.py) ejecutó cinco controles de comportamiento de los bloques publicados con Node 24.24.0, incluidas dos variantes defectuosas; compilación estática y aprendizaje real siguen pendientes. Consulta la evidencia técnica solo después del intento.
