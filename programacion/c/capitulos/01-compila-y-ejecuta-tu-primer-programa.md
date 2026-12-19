# 01 · Compila y ejecuta tu primer programa en C

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-guarda-numeros-y-muestra-un-total.md)

## De qué trata este capítulo

Vas a escribir un saludo que puedas abrir como programa. `hola.c` es texto que puedes editar; el **compilador** GCC lo traduce a un ejecutable. Dentro del código, `main` marca dónde empieza y `puts` muestra un mensaje en pantalla. En la terminal usarás `gcc` para construir el programa y luego abrirás el archivo que se creó. Son dos pasos distintos: si el primero falla, todavía no hay un programa nuevo que abrir.

**Al terminar:** Distinguir el archivo que editas del ejecutable que crea GCC.

![Escribe hola.c → GCC lo compila → ./hola muestra el texto](../assets/01-recorrido.svg)

Antes de seguir, distingue dos cosas: `#include <stdio.h>` pone a disposición la declaración de `puts`; `return 0;` indica que el programa terminó bien. Predice qué frase aparecerá si cambias el texto entre comillas y qué pasará si solo guardas el archivo pero no lo compilas de nuevo.

## ¿Por qué?
Antes de escribir un programa grande, conviene comprobar con uno pequeño que tu equipo puede convertirlo y abrirlo.

## ¿Para qué?
Distinguir el archivo que editas del ejecutable que crea GCC.

## ¿Cómo?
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

**Comprueba el resultado.** La terminal imprime una línea: `Taller de C listo`. Si la compilación termina sin mensajes, eso es normal.

## ¿Cuándo usarlo?
Cuando estás preparando el entorno por primera vez o quieres confirmar que editaste el archivo correcto.

## Ponlo en práctica
Cambia el mensaje a `Hoy aprendo C`. Compila y ejecuta otra vez.

<details>
<summary>Comprueba tu respuesta</summary>

Debe salir `Hoy aprendo C`. Si ves el texto inicial, comprueba que guardaste el archivo y que la nueva compilación terminó bien.

</details>

[Continúa al capítulo 02 →](02-guarda-numeros-y-muestra-un-total.md)
