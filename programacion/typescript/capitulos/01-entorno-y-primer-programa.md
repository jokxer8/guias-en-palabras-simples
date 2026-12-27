# 01 · JavaScript, TypeScript y primer programa

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 02 →](02-variables-y-tipos-basicos.md)

**Meta:** Distinguir editor, comprobación, JavaScript generado y salida.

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

![Editor: hola.ts; Comprueba y genera JS; Ejecuta: saludo.](../assets/mapa-01.svg)

### ¿Cómo?

**1. Abre el [TypeScript Playground oficial](https://www.typescriptlang.org/play).** Es un editor de práctica en el navegador. No pegues datos reales. Observa el panel TypeScript a la izquierda y el resultado generado de JavaScript a la derecha. Según versión, las opciones y botones pueden variar.

**2. Escribe el programa en el panel TypeScript.**

~~~typescript
console.log("Hola, TypeScript");
~~~

La coma dentro de las comillas es parte del saludo. El JavaScript generado se parece al original porque aún no escribimos ningún tipo especial. Pulsa Run (ejecutar); consulta la salida en Logs. Debe mostrar `Hola, TypeScript` (algunas vistas añaden formato).

**3. Ruta local opcional.** Si tienes Node.js y el compilador TypeScript disponibles, crea una carpeta vacía de práctica y guarda el código en `hola.ts`. Consulta las [opciones oficiales de instalación](https://www.typescriptlang.org/download/) si te faltan; el Playground evita instalar. En una terminal situada en esa carpeta, escribe `tsc --version` para ver la versión del compilador y `node --version` para la del ejecutor. Dos guiones introducen una opción; `version` solicita la versión de la herramienta. Si el comando no se reconoce, no continúes por la ruta local; vuelve al Playground.

Escribe `tsc --noEmitOnError hola.ts`. `--noEmitOnError` significa que el compilador no genera archivos nuevos si detecta errores. Si la orden termina correctamente, en esta carpeta aparecerá `hola.js`. Ejecuta `node hola.js` solo después de una compilación correcta; la terminal muestra el saludo. Si falla la compilación, no ejecutes un JavaScript anterior aunque siga en la carpeta.

**4. Reconoce errores.** En el Playground quita temporalmente la comilla final, sin pulsar Run. Debe marcar el problema de escritura. Reponla y comprueba que desaparezca. Cambiar el saludo a otro texto válido no genera error, pero sí modifica el resultado.

### ¿Cuándo usarlo?

Utiliza el Playground para probar conceptos sin preparar proyectos. Usa editor y terminal cuando necesites conservar, compilar y ejecutar tus archivos en tu propia carpeta.

### Práctica

Escribe un mensaje que diga `Listo para practicar`. Antes de ejecutar, indica qué aparecerá y cuáles símbolos no aparecerán. Después cambia el punto final del mensaje (añádelo dentro de las comillas) y predice la nueva salida.

[Ver pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación técnica parcial (comportamiento):** Node.js 24.24.0 mostró el saludo y las dos variantes de la práctica en memoria (3 comprobaciones de salida JavaScript). El ejemplo no contiene anotaciones de tipo. No se ejecutó el compilador tsc ni el Playground; la comprobación estática, el diagnóstico de escritura y la generación del archivo siguen pendientes.

Fuentes: [TypeScript para principiantes](https://www.typescriptlang.org/docs/handbook/typescript-from-scratch.html) · [Primeros pasos con TypeScript](https://www.typescriptlang.org/docs/handbook/typescript-tooling-in-5-minutes.html) · [Playground](https://www.typescriptlang.org/play) · [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html).

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 02 →](02-variables-y-tipos-basicos.md)
