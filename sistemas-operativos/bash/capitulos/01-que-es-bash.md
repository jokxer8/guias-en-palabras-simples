# 01 · Qué es Bash y tu primer comando

[← Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: argumentos y comillas](02-argumentos-y-comillas.md)

## Antes de seguir

Así puedes leer la orden antes de usarla: `printf` pide que aparezca un mensaje; `%s` marca dónde va la frase y `\n` hace que el cursor pase a otra línea. Si cambias solo la frase, predice qué parte verás cambiar y cuál no aparece literalmente.

## De qué trata este capítulo

Una terminal es la ventana donde escribes; Bash es el programa que interpreta lo que le pides dentro de esa ventana. Vamos a probar una orden que no modifica archivos: `printf` muestra texto. Le darás un **formato** (cómo presentar el mensaje) y una **frase** (qué mostrar). Primero verás esa frase en pantalla, no un programa instalado ni un archivo nuevo.

**Meta:** distinguir la terminal de Bash y mostrar una frase sin modificar archivos.

## De lo que escribes a lo que aparece en pantalla

**¿Por qué?** La terminal y Bash parecen lo mismo porque los usas juntos, pero hacen trabajos distintos.

**¿Para qué?** Distinguirlos te ayuda a entender por qué una instrucción de Bash no tiene por qué funcionar en otro intérprete.

**¿Cómo?** Abre la terminal de tu Ubuntu de práctica. Ejecuta la primera línea para iniciar Bash sin cargar los archivos habituales de inicio y la segunda para comprobar que responde:

~~~bash
bash --noprofile --norc
printf '%s\n' 'Hola, Bash'
~~~

La terminal recoge lo que escribes. Bash entiende la instrucción y ejecuta `printf`, que imprime la frase. En el formato, `%s` indica dónde va el texto y `\n` añade un salto de línea. Las comillas mantienen junta la frase.

**¿Cuándo usarlo?** Cuando quieras probar una instrucción antes de guardarla en un guion. Un solo comando puede bastar para una tarea puntual.

~~~mermaid
flowchart LR
 A["Tú escribes"] --> B["La terminal recoge la línea"]
 B --> C["Bash interpreta la orden"]
 C --> D["La terminal muestra el resultado"]
~~~

**Comprueba:** cambia solo «Hola, Bash» por «Estoy aprendiendo Bash» y predice la salida. Debes ver la frase nueva en una sola línea. Cuando hayas confirmado que abriste la sesión de Bash de práctica, usa `exit` una vez para volver a la sesión anterior. Si no tienes VM, marca «solo lectura».

**Fuente:** [Manual de referencia de GNU Bash](https://www.gnu.org/software/bash/manual/bash.html).
