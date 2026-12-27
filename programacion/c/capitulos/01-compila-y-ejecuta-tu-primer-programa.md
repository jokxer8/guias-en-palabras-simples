# 01 · Compila y ejecuta tu primer programa en C

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

Vas a escribir un saludo que puedas abrir como programa. `hola.c` es texto que puedes editar; el **compilador** GCC lo traduce a un ejecutable. Dentro del código, `main` marca dónde empieza y `puts` muestra un mensaje en pantalla. En la terminal usarás `gcc` para construir el programa y luego abrirás el archivo que se creó. Son dos pasos distintos: si el primero falla, todavía no hay un programa nuevo que abrir.

**Al terminar:** Distinguir el archivo que editas del ejecutable que crea GCC.

## Prepara el terreno

**Antes de comenzar:** Usa una terminal Bash y un editor de texto; verifica `gcc --version` antes de seguir. Crea una carpeta vacía y abre allí la terminal.

**Dos formas de avanzar:** Puedes empezar en papel prediciendo la salida; para demostrar ejecución necesitas editor, terminal y GCC autorizado. Si gcc --version no devuelve una versión, no instales nada por obligación: marca pendiente la compilación. El capítulo 01 explica cómo construir y comprobar el ejecutable. No es necesario conocer Bash; los comandos se explican allí.

**Explora antes de empezar:** Has escrito un mensaje en papel; ahora piensa qué tendría que hacer una herramienta para convertirlo en un aviso que puedas abrir. Distingue el archivo que editas del programa que ejecutas.

**Piezas que debes reconocer:** Las llaves delimitan el cuerpo de main; `void` indica que no recibe argumentos; int indica que devuelve un entero; paréntesis delimitan argumentos; comillas delimitan texto; punto y coma termina una instrucción. En la terminal `-std=c17` selecciona C17; `-Wall`, `-Wextra` y `-pedantic` habilitan avisos; `-o` nombra el ejecutable; `&&` solo ejecuta la segunda orden si la primera funciona.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Escribe hola.c → GCC lo compila → ./hola muestra el texto](../assets/01-recorrido.svg)

</details>

Antes de seguir, distingue dos cosas: `#include <stdio.h>` pone a disposición la declaración de `puts`; `return 0;` indica que el programa terminó bien. Predice qué frase aparecerá si cambias el texto entre comillas y qué pasará si solo guardas el archivo pero no lo compilas de nuevo.

## ¿Por qué?
Antes de escribir un programa grande, conviene comprobar con uno pequeño que tu equipo puede convertirlo y abrirlo.

## ¿Para qué?
Distinguir el archivo que editas del ejecutable que crea GCC.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.
Crea una carpeta de práctica y guarda este archivo como `hola.c`. `main` es donde empieza el programa. `puts` muestra el texto y baja a la línea siguiente; `stdio.h` permite usar esa función.

Archivo: `hola.c`.

```c
#include <stdio.h>

int main(void)
{
    puts("Taller de C listo");
    return 0;
}
```

```bash
gcc -std=c17 -Wall -Wextra -pedantic hola.c -o hola && ./hola
```

<details>
<summary>Comprueba después de probar</summary>

**Comprueba el resultado.** La terminal imprime una línea: `Taller de C listo`. Si la compilación termina sin mensajes, eso es normal.

</details>

## ¿Cuándo usarlo?
Cuando estás preparando el entorno por primera vez o quieres confirmar que editaste el archivo correcto.

## Modificación guiada
Cambia el mensaje a `Hoy aprendo C`. Compila y ejecuta otra vez.

<details>
<summary>Comprueba tu respuesta</summary>

Debe salir `Hoy aprendo C`. Si ves el texto inicial, comprueba que guardaste el archivo y que la nueva compilación terminó bien.

</details>



## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Saludo de biblioteca.

**Entregable, restricciones y aceptación:** entrega un programa que emita una línea con "Biblioteca abierta"; prueba dos ejecuciones sin cambiar el archivo. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Aviso de dos líneas de un taller.

**Entregable, restricciones y aceptación:** entrega código con dos mensajes "Entrada" y "Salida", en ese orden; no uses variables. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Una persona guarda un aviso nuevo pero ve el anterior.

**Entregable, restricciones y aceptación:** reproduce dos versiones en archivos separados dentro de tu carpeta, entrega una tabla fuente/compilación/ejecutable y demuestra cuál imprime cada frase. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Se imprime un mensaje anterior: registra hora de guardado, comando y estado; compara con una compilación nueva, sin anticipar qué falló. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Un aviso de recepción dice «Mesa 2»; escribe un programa que lo muestre y compila una vez.
- En 7 días: Escribe «Entrada A» y «Entrada B» en dos líneas; identifica el archivo fuente y el ejecutable que compruebas.
- En 30 días: En un laboratorio, el aviso «Cerrado» debe sustituirse por «Abierto»; conserva el ejecutable anterior con otro nombre y demuestra qué versión ejecutas.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 02](02-guarda-numeros-y-muestra-un-total.md) después de intentar las prácticas.
