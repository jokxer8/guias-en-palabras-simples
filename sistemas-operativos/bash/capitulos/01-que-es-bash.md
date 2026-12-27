# 01 · Qué es Bash y tu primer comando

[← Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: argumentos y comillas](02-argumentos-y-comillas.md)

## Antes del ejemplo: recuerda y prepara

Imagina que le das una instrucción a alguien para mostrar una frase. ¿Qué le dices y qué esperas ver? No necesitas haber usado una terminal.

`bash --noprofile --norc` abre Bash sin perfiles de inicio; `printf` usa `%s` y `\n`; las comillas delimitan argumentos.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

## De qué trata este capítulo

Una terminal es la ventana donde escribes; Bash es el programa que interpreta lo que le pides dentro de esa ventana. Vamos a probar una orden que no modifica archivos: `printf` muestra texto. Le darás un **formato** (cómo presentar el mensaje) y una **frase** (qué mostrar). En el formato de nuestro ejemplo, `%s` marca dónde aparecerá la frase y `\n` pasa el cursor a la línea siguiente. Primero verás esa frase en pantalla, no un programa instalado ni un archivo nuevo.

**Meta:** distinguir la terminal de Bash y mostrar una frase sin modificar archivos.

## De lo que escribes a lo que aparece en pantalla

**¿Por qué?** La terminal y Bash parecen lo mismo porque los usas juntos, pero hacen trabajos distintos.

**¿Para qué?** Distinguirlos te ayuda a entender por qué una instrucción de Bash no tiene por qué funcionar en otro intérprete.

**¿Cómo?** Abre la terminal de tu Ubuntu de práctica. Ejecuta la primera línea para iniciar Bash sin cargar los archivos habituales de inicio y la segunda para comprobar que responde:

~~~bash
bash --noprofile --norc
printf '%s\n' 'Hola, Bash'
~~~

La terminal recoge lo que escribes. Bash entiende la instrucción y ejecuta `printf`, que imprime la frase. Las comillas mantienen junta la frase.

**¿Cuándo usarlo?** Cuando quieras probar una instrucción antes de guardarla en un guion. Un solo comando puede bastar para una tarea puntual.

~~~mermaid
flowchart LR
 A["Tú escribes"] --> B["La terminal recoge la línea"]
 B --> C["Bash interpreta la orden"]
 C --> D["La terminal muestra el resultado"]
~~~

**Comprueba:** cambia solo «Hola, Bash» por «Estoy aprendiendo Bash» y predice la salida. Debes ver la frase nueva en una sola línea. Ahora escribe una orden que muestre el nombre de tu propio ejemplo de práctica, sin cambiar el formato. Explica dónde escribiste la orden y qué programa la interpretó. Cuando hayas confirmado que abriste la sesión de Bash de práctica, usa `exit` una vez para volver a la sesión anterior. Si no tienes VM, marca «solo lectura».

**Fuente:** [Manual de referencia de GNU Bash](https://www.gnu.org/software/bash/manual/bash.html).

## Comprueba tu autonomía

**Datos para las actividades:** Usa las frases «Hola, Bash», «Aula de práctica» y «Revisar acta»; en las tres conserva el formato de una línea.

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice cuántas líneas imprimirá un mensaje con un único marcador. | Predicción anotada y conteo de saltos de línea en la salida; explica el papel del formato. |
| Intermedia · transfiere | Cambia solo la frase a «Aula de práctica»; compara la salida antes y después. | Compara texto antes/después de alterar solo la frase; conserva formato y número de líneas. |
| Difícil · decide | Diseña una orden para mostrar tu tarea ficticia en una sola línea sin escribir archivos. | Orden reproducible que imprime una tarea en una línea y no crea archivos; anota salida observada. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-01) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-01).

**Recuperación activa:**

- **24 horas:** Sin mirar, predice y escribe una orden que muestre «Llevar dos libros» en una sola línea.
- **7 días:** En Bash de práctica, prepara dos órdenes separadas para mostrar «Entrada A» y «Salida B» con el mismo formato de una línea. Predice ambas salidas sin ejecutar; identifica qué parte del comando cambiaste y cuál permaneció.
- **30 días:** Un cartel debía mostrar «Registro listo» y alguien escribió `printf '%s' 'Registro listo'`. Predice qué sucede con el cursor y corrige solo el formato para que termine en un salto. Explica por qué la corrección se aplica a cualquier mensaje, sin escribir archivos.

[Contrasta estos dos repasos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#capítulo-01). Los plazos son orientativos y comienzan al estudiar esta lección. La recuperación del módulo tiene su propio calendario a partir del cierre de todo el tramo.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](02-argumentos-y-comillas.md).
