# 01 · JavaScript, TypeScript y primer programa

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Distinguir editor, comprobación, JavaScript generado y salida.


### Antes de continuar

**Requisitos:** Un editor y el Playground oficial enlazado en esta lección; si ya tienes tsc y Node, la alternativa local también se explica aquí. No necesitas programar antes.

**Dos formas de avanzar:** Puedes razonar en papel; para comprobar tipos usa el Playground oficial o tsc ya disponible, y para ejecución observa JavaScript generado. Una salida en Node sin comprobación de tipos no sustituye la compilación. No necesitas JavaScript previo ni instalar nada para la ruta de navegador.

**Explora antes de empezar:** Imagina que escribes un mensaje en un archivo pero todavía no lo ves en pantalla. Qué tendría que ocurrir para mostrarlo? No necesitas conocer JavaScript todavía.

**La regla que vamos a investigar:** Una llamada por mensaje; comillas delimitan el dato, punto accede al método.

## Antes de escribir: una instrucción y dos lenguajes

Quieres abrir un programa que salude a quien lo usa. Antes de crear una página completa, puedes aprender cómo se escribe una instrucción y cómo llega a ejecutarse.

JavaScript es un lenguaje que puede ejecutarse en el navegador o en un entorno como Node.js. TypeScript amplía JavaScript con una forma de describir y comprobar los tipos de datos antes de ejecutar. Por ejemplo, más adelante podrás declarar que un precio debe ser un número y que un nombre debe ser texto. El compilador convierte TypeScript en JavaScript. Comprobar tipos y ejecutar código son dos tareas distintas: comprobar los tipos no garantiza que una fórmula sea correcta.

- `console` representa la consola de mensajes. El punto `.` permite acceder a una parte de ella llamada `log`, una función que muestra información.
- Los paréntesis de `console.log()` rodean el valor que le pasas. Las comillas rectas delimitan un texto; el texto aparece sin esas comillas. La coma que veremos dentro de las comillas es parte del saludo, no un separador de argumentos.
- El punto y coma `;` marca el fin de la instrucción. En esta guía lo escribiremos de forma explícita.
- Un archivo `.ts` contiene TypeScript; un archivo `.js` contiene JavaScript. El editor es donde escribes; el compilador revisa y transforma las instrucciones; el motor JavaScript las ejecuta.

### ¿Por qué?

Un error puede aparecer al escribir, al comprobar los tipos o al ejecutar. Separar esos pasos te ayuda a encontrar dónde está el problema.

### ¿Para qué?

Para escribir el primer programa en un entorno sencillo y comparar el código escrito, el generado y el mensaje que muestra.

## Del ejemplo a una hipótesis

**Predice primero:** Qué texto se verá al usar `console.log("Hola, TypeScript")` y qué signos no aparecerán? Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1. Abre el [TypeScript Playground oficial](https://www.typescriptlang.org/play).** Es un editor de práctica en el navegador. No pegues datos reales. Observa el panel TypeScript a la izquierda y el resultado generado de JavaScript a la derecha. Según versión, las opciones y botones pueden variar.

**2. Escribe el programa en el panel TypeScript.**

~~~typescript
console.log("Hola, TypeScript");
~~~

La coma dentro de las comillas es parte del saludo. El JavaScript generado se parece al original porque aún no escribimos ningún tipo especial. Pulsa Run (ejecutar); consulta la salida en Logs. Debe mostrar `Hola, TypeScript` (algunas vistas añaden formato).

**3. Ruta local opcional.** Si tienes Node.js y el compilador TypeScript disponibles, crea una carpeta vacía de práctica y guarda el código en `hola.ts`. Consulta las [opciones oficiales de instalación](https://www.typescriptlang.org/download/) si te faltan; el Playground evita instalar. En una terminal situada en esa carpeta, escribe `tsc --version` para ver la versión del compilador y `node --version` para la del ejecutor. Dos guiones introducen una opción; `version` solicita la versión de la herramienta. Si el comando no se reconoce, no continúes por la ruta local; vuelve al Playground.

Escribe `tsc --noEmitOnError hola.ts`. `--noEmitOnError` significa que el compilador no genera archivos nuevos si detecta errores. Si la orden termina correctamente, en esta carpeta aparecerá `hola.js`. Ejecuta `node hola.js` solo después de una compilación correcta; la terminal muestra el saludo. Si falla la compilación, no ejecutes un JavaScript anterior aunque siga en la carpeta.

**4. Reconoce errores.** En el Playground quita temporalmente la comilla final, sin pulsar Run. Debe marcar el problema de escritura. Reponla y comprueba que desaparezca. Cambiar el saludo a otro texto válido no genera error, pero sí modifica el resultado.


![Editor: hola.ts; Comprueba y genera JS; Ejecuta: saludo.](../assets/mapa-01.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Utiliza el Playground para probar conceptos sin preparar proyectos. Usa editor y terminal cuando necesites conservar, compilar y ejecutar tus archivos en tu propia carpeta.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Muestra «Turno 4» en un archivo nuevo y anota qué parte delimita el mensaje.

**Aceptación:** Entrega el archivo y anota qué signos delimitan el texto pero no se imprimen; coteja la línea completa.

#### 2 · Intermedia — transferencia

Escribe un mensaje que diga `Listo para practicar`. Antes de ejecutar, indica qué aparecerá y cuáles símbolos no aparecerán. Después cambia el punto final del mensaje (añádelo dentro de las comillas) y predice la nueva salida.

**Aceptación:** Compara la salida antes y después de añadir puntuación dentro de las comillas, sin alterar la llamada.

#### 3 · Difícil — creación y diagnóstico

Prepara dos instrucciones que muestran la recepción de un pedido y su cierre; invierte su orden y justifica la salida.

**Incidencia sin causa revelada:** Un compañero no ve su mensaje actualizado. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Registra las dos secuencias de mensajes, explica el orden y documenta cómo comprobarías si se ejecutó un archivo antiguo.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba distingue fuente TS, JS y salida; diagnóstico pendiente si no hay tsc. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Muestra «Prueba 6» en un archivo .ts nuevo.
- En 7 días: Muestra «Entrada confirmada» y luego añade signo de exclamación dentro de comillas; compara mensajes.
- En 30 días: Un pedido dice «Pendiente» aunque cambiaste a «En curso»; guarda dos variantes y registra dónde ves fuentes, JavaScript y salida.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación técnica parcial (comportamiento):** Node.js 24.24.0 mostró el saludo y las dos variantes de la práctica en memoria (3 comprobaciones de salida JavaScript). El ejemplo no contiene anotaciones de tipo. No se ejecutó el compilador tsc ni el Playground; la comprobación estática, el diagnóstico de escritura y la generación del archivo siguen pendientes.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [TypeScript para principiantes](https://www.typescriptlang.org/docs/handbook/typescript-from-scratch.html) · [Primeros pasos con TypeScript](https://www.typescriptlang.org/docs/handbook/typescript-tooling-in-5-minutes.html) · [Playground](https://www.typescriptlang.org/play) · [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html).

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 02](02-variables-y-tipos-basicos.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.
