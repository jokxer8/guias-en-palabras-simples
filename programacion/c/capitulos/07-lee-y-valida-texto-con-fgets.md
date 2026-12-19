# 07 · Lee y valida texto sin superar el tamaño del búfer

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-guarda-datos-con-arreglos-y-cadenas.md) · [Siguiente →](08-entiende-direcciones-punteros-y-duracion.md)

Pide una etiqueta corta para un cajón. Si no cabe en el espacio previsto, el programa debe avisar en lugar de aceptar solo un fragmento.

## Antes de seguir

Piensa en `etiqueta` como un espacio de ocho casillas. `fgets` recibe el espacio, su tamaño y `stdin` (la entrada habitual del teclado); reserva sitio para `\0`, la marca de fin del texto. Con siete letras exactas todavía queda una duda: ¿la siguiente entrada es un salto o una octava letra? Predice cuáles de esas dos entradas deben aceptarse.

## ¿Por qué?

Una cadena en C necesita sitio para sus bytes y para el terminador nulo. La entrada del usuario no siempre tiene el tamaño que esperas.

## ¿Para qué?

fgets limita cuánto escribe. El programa decide qué hacer con una línea vacía, una demasiado larga o una entrada que terminó sin salto.

## ¿Cómo?

Usa ocho bytes y reserva uno para el terminador. Si fgets leyó el salto, quítalo. Si no, lee un carácter más: un salto o fin de archivo normal permite aceptar el texto exacto; cualquier otro valor indica que la línea era más larga. Se descarta lo que sobra. El ejemplo presupone texto simple sin bytes nulos incrustados; para practicar usa letras ASCII.

![ABCDEFG + salto → Caben 7 bytes + terminador → Guardada: ABCDEFG](../assets/07-recorrido.svg)

```c
#include <stdio.h>
#include <string.h>

int main(void)
{
    char etiqueta[8];
    if (fgets(etiqueta, sizeof etiqueta, stdin) == NULL) {
        puts(ferror(stdin) ? "Error de lectura." : "No hay entrada.");
        return 1;
    }

    char *salto = strchr(etiqueta, '\n');
    if (salto != NULL) {
        *salto = '\0';
    } else {
        int siguiente = getchar();
        if (ferror(stdin)) {
            puts("Error de lectura.");
            return 1;
        }
        if (siguiente != '\n' && siguiente != EOF) {
            do {
                siguiente = getchar();
            } while (siguiente != '\n' && siguiente != EOF);
            puts(ferror(stdin) ? "Error de lectura." : "Etiqueta demasiado larga.");
            return 1;
        }
    }

    if (etiqueta[0] == '\0') {
        puts("Etiqueta vacía.");
        return 1;
    }
    printf("Guardada: %s\n", etiqueta);
    return 0;
}
```

## ¿Cuándo usarlo?

Úsalo para entradas de longitud acotada. Con UTF-8 una letra con tilde puede ocupar más de un byte, por lo que 7 bytes no siempre equivalen a 7 letras.

## Práctica: comprueba el resultado

Guarda el ejemplo como lectura.c. Compila con `gcc -std=c17 -Wall -Wextra -pedantic lectura.c -o lectura` y ejecuta `./lectura` de nuevo para cada entrada: Torn, ABCDEFG, ABCDEFGH y solo Enter.

<details>
<summary>Comprueba tu resultado</summary>

Torn y ABCDEFG se guardan. ABCDEFGH se rechaza. Solo Enter da «Etiqueta vacía». Una entrada vacía por fin de archivo da «No hay entrada».

</details>

## Un paso más

Prueba `printf '%s' ABCDEFG | ./lectura`. También se acepta: tiene siete bytes y termina al acabarse la entrada, sin pulsar Enter.

**Fuente de consulta:** [WG14: borrador de C11, secciones 7.21.7.2 y 7.21.7.6](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).
