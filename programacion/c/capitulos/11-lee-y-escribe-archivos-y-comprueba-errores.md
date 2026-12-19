# 11 · Lee y escribe archivos, y comprueba errores

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](10-maneja-memoria-dinamica.md) · [Siguiente →](12-practicas-faciles-calcula-decide-y-repite.md)

![Abre la entrada → copia por bloques → comprueba el cierre](../assets/11-recorrido.svg)

## Antes de seguir

`fopen` abre el archivo y devuelve un identificador que usas para leer o escribir. `fclose` lo cierra y también hay que comprobar su resultado en la salida, porque puede fallar al terminar de escribir. Antes del programa, predice qué debe ocurrir si falta la entrada o si ya existe la copia. Usa solo una carpeta de práctica.

## ¿Por qué?
Un programa puede abrir un archivo, empezar a escribir y fallar al guardar. Si solo compruebas la apertura, puedes anunciar que guardaste algo que quedó incompleto.

## ¿Para qué?
Copiar un archivo de texto corto y dar un resultado distinto cuando falta la entrada o falla la escritura.

## ¿Cómo?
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

## Práctica y comprobación
1. Compila con `gcc -std=c17 -Wall -Wextra -Wpedantic main.c -o copiar`. Ejecuta `./copiar` y comprueba que las dos líneas aparecen en `copia.txt`.
2. Ejecuta de nuevo: debe rechazar la copia que ya existe. Comprueba que no cambió.
3. En otra carpeta de prueba, arranca sin `entrada.txt`. Debe fallar sin crear `copia.txt`.
4. Prueba una entrada vacía: una copia vacía es válida. Prueba una línea de 100 letras: debe salir completa, aunque se lea en varios bloques.

Si la escritura o el cierre fallan, la salida puede quedar parcial. No la uses; revisa la causa y repite en otra carpeta de prueba.

[Referencia del comité de C, biblioteca de entrada y salida (§7.21)](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)
