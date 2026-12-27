# 07 · Lee y valida texto sin superar el tamaño del búfer

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-guarda-datos-con-arreglos-y-cadenas.md)

Pide una etiqueta corta para un cajón. Si no cabe en el espacio previsto, el programa debe avisar en lugar de aceptar solo un fragmento.

## Prepara el terreno

**Antes de comenzar:** Capítulos 03,04,06; solo ASCII; copia local del ejemplo. El acceso por puntero necesario se introduce aquí de forma puntual y se profundiza en 08.

**Recupera sin mirar:** Recupera tamaño del arreglo y terminador; por qué ocho bytes no permiten ocho letras ASCII. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** `NULL` marca ausencia; `==` y `!=` comparan; `&&` exige ambas condiciones; `?:` elige una de dos expresiones; strchr localiza un carácter y devuelve dirección o `NULL`; *salto modifica ese carácter; `getchar` devuelve int para poder representar EOF; `do…while` ejecuta primero y comprueba después; `ferror` diferencia fallo de lectura; las comillas simples representan un carácter.

## Antes de seguir

Piensa en `etiqueta` como un espacio de ocho casillas. `fgets` recibe el espacio, su tamaño y `stdin` (la entrada habitual del teclado); reserva sitio para `\0`, la marca de fin del texto. Con siete letras exactas todavía queda una duda: ¿la siguiente entrada es un salto o una octava letra? Predice cuáles de esas dos entradas deben aceptarse.

## ¿Por qué?

Una cadena en C necesita sitio para sus bytes y para el terminador nulo. La entrada del usuario no siempre tiene el tamaño que esperas.

## ¿Para qué?

fgets limita cuánto escribe. El programa decide qué hacer con una línea vacía, una demasiado larga o una entrada que terminó sin salto.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

Usa ocho bytes y reserva uno para el terminador. Si fgets leyó el salto, quítalo. Si no, lee un carácter más: un salto o fin de archivo normal permite aceptar el texto exacto; cualquier otro valor indica que la línea era más larga. Se descarta lo que sobra. El ejemplo presupone texto simple sin bytes nulos incrustados; para practicar usa letras ASCII.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![ABCDEFG + salto → Caben 7 bytes + terminador → Guardada: ABCDEFG](../assets/07-recorrido.svg)

</details>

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

## Modificación guiada

Guarda el ejemplo como lectura.c. Compila con `gcc -std=c17 -Wall -Wextra -pedantic lectura.c -o lectura` y ejecuta `./lectura` de nuevo para cada entrada: Torn, ABCDEFG, ABCDEFGH y solo Enter.

<details>
<summary>Comprueba tu resultado</summary>

Torn y ABCDEFG se guardan. ABCDEFGH se rechaza. Solo Enter da «Etiqueta vacía». Una entrada vacía por fin de archivo da «No hay entrada».

</details>

## Un paso más

Prueba `printf '%s' ABCDEFG | ./lectura`. También se acepta: tiene siete bytes y termina al acabarse la entrada, sin pulsar Enter.

**Fuente de consulta:** [WG14: borrador de C11, secciones 7.21.7.2 y 7.21.7.6](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Una caja acepta hasta siete caracteres ASCII.

**Entregable, restricciones y aceptación:** prepara pruebas "A", "ABCDEFG", "ABCDEFGH" y línea vacía; entrega tabla aceptada/rechazada y código de salida. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Crea una segunda variante para búfer de seis bytes de capacidad total, incluido el terminador nulo.

**Entregable, restricciones y aceptación:** prueba cinco y seis caracteres ASCII sin alterar el programa original. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Prueba etiqueta de siete caracteres con y sin salto final y una de ocho sin salto.

**Entregable, restricciones y aceptación:** explica con un diagrama qué consume la segunda lectura en cada caso. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Una etiqueta queda truncada, anota longitud, presencia de salto y fin de entrada; inspecciona la condición de aceptación antes de reparar. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Con búfer de cinco posiciones prueba «ABCD», «ABCDE» y vacío.
- En 7 días: Conserva una variante de seis posiciones; compara «12345» y «123456» con y sin salto.
- En 30 días: Dibuja qué bytes faltan por leer si recibe «ABCDE» sin salto o «ABCDEF» y capacidad 6; distingue EOF normal de exceso y prueba ambas.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 08](08-entiende-direcciones-punteros-y-duracion.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.
