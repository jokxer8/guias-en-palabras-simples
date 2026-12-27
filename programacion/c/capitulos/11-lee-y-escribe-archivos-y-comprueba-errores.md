# 11 · Lee y escribe archivos, y comprueba errores

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](10-maneja-memoria-dinamica.md)

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Abre la entrada → copia por bloques → comprueba el cierre](../assets/11-recorrido.svg)

</details>

## Prepara el terreno

**Antes de comenzar:** Capítulos 07,08,10: cadenas y punteros; carpeta desechable nueva, no archivos personales.

**Recupera sin mirar:** Recupera qué devuelve fgets y por qué el bloque puede no coincidir con una línea. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** FILE * identifica el flujo; "r" abre lectura; "wx" crea si no existe; `fputs` devuelve EOF al fallar; perror muestra diagnóstico; break sale del bucle; `while` comprueba antes de cada vuelta; retorno distinto de cero marca fallo.

## Antes de seguir

`fopen` abre el archivo y devuelve un identificador que usas para leer o escribir. `fclose` lo cierra y también hay que comprobar su resultado en la salida, porque puede fallar al terminar de escribir. Antes del programa, predice qué debe ocurrir si falta la entrada o si ya existe la copia. Usa solo una carpeta de práctica.

## ¿Por qué?
Un programa puede abrir un archivo, empezar a escribir y fallar al guardar. Si solo compruebas la apertura, puedes anunciar que guardaste algo que quedó incompleto.

## ¿Para qué?
Copiar un archivo de texto corto y dar un resultado distinto cuando falta la entrada o falla la escritura.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.
Trabaja en una carpeta nueva. Crea `entrada.txt` con las líneas «Leche» y «Pan». El modo `r` abre un archivo existente; `wx` crea uno nuevo y rechaza uno que ya exista (C11 en adelante). `fgets` devuelve bloques de hasta 63 caracteres en este ejemplo. Si una línea es más larga, puede ocupar varios bloques: aquí no contamos bloques como líneas.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    FILE *entrada = fopen("entrada.txt", "r");
    if (entrada == NULL) {
        perror("No se pudo abrir la entrada");
        return EXIT_FAILURE;
    }

    FILE *salida = fopen("copia.txt", "wx");
    if (salida == NULL) {
        perror("No se pudo crear la copia");
        fclose(entrada);
        return EXIT_FAILURE;
    }

    char bloque[64];
    int bien = 1;
    while (fgets(bloque, sizeof bloque, entrada) != NULL) {
        if (fputs(bloque, salida) == EOF) {
            bien = 0;
            break;
        }
    }
    if (ferror(entrada)) bien = 0;
    if (fclose(entrada) == EOF) bien = 0;
    if (fclose(salida) == EOF) bien = 0;
    if (!bien) {
        fputs("Copia incompleta: no uses el archivo generado.\n", stderr);
        return EXIT_FAILURE;
    }
    puts("Copia comprobada por el programa.");
    return EXIT_SUCCESS;
}
```

## ¿Cuándo usarlo?
Para leer archivos de texto y producir una salida nueva. Este ejemplo no copia archivos binarios, compara sumas de verificación ni protege contra un corte eléctrico.

## Modificación guiada
1. Compila con `gcc -std=c17 -Wall -Wextra -Wpedantic main.c -o copiar`. Ejecuta `./copiar` y comprueba que las dos líneas aparecen en `copia.txt`.
2. Ejecuta de nuevo: debe rechazar la copia que ya existe. Comprueba que no cambió.
3. En otra carpeta de prueba, arranca sin `entrada.txt`. Debe fallar sin crear `copia.txt`.
4. Prueba una entrada vacía: una copia vacía es válida. Prueba una línea de 100 letras: debe salir completa, aunque se lea en varios bloques.

Si la escritura o el cierre fallan, la salida puede quedar parcial. No la uses; revisa la causa y repite en otra carpeta de prueba.

[Referencia del comité de C, biblioteca de entrada y salida (§7.21)](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Copia un texto ficticio "Aula" y "Mesa" a un archivo nuevo.

**Entregable, restricciones y aceptación:** comprueba igualdad de contenido y estado del proceso. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Prueba entrada vacía, ausente y una copia preexistente con texto "CONSERVAR" en tres carpetas.

**Entregable, restricciones y aceptación:** entrega estados y contenido antes/después. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Prepara un texto ASCII de 125 caracteres sin salto.

**Entregable, restricciones y aceptación:** copia y comprueba longitud y contenido contra original, justifica por qué no debes contar bloques como filas. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Si no se crea la copia, registra existencia de entrada/salida, primer error y estado; no borres archivos para forzar éxito. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Copia dos líneas «Tiza» y «Pizarra» a archivo nuevo en carpeta ficticia; compara contenido.
- En 7 días: Prueba un original vacío, uno ausente y una salida con «NO CAMBIAR» en tres carpetas.
- En 30 días: Copia 70 caracteres ASCII sin salto final con el búfer del ejemplo; verifica longitud, igualdad y que no se sobrescribió otra copia.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

## Antes de pasar al siguiente módulo

Comprueba estas capacidades: Dos fuentes enlazadas y fichas independientes; Valida rango antes de reservar y libera después; Distingue vacío, ausente y copia existente.

[Evaluación del módulo 3](../EVALUACIONES-ACUMULATIVAS.md#modulo-3) · [Rúbrica acumulativa (100 puntos)](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo de este módulo](09-agrupa-datos-y-separa-archivos.md) · [Rectificación después de intentar](../practicas/evaluaciones-acumulativas-rectificacion.md#modulo-3). Intenta sin ayuda; anota pistas o solución consultadas. Puedes continuar libremente, pero si faltan requisitos esenciales vuelve al tramo de refuerzo y repite con sus nuevos datos antes de declarar autonomía.

[Continuar al capítulo 12](12-practicas-faciles-calcula-decide-y-repite.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.
