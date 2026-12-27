# C · Rectifica las evaluaciones acumulativas

[Enunciados](../EVALUACIONES-ACUMULATIVAS.md)

No abras hasta registrar predicción y probar tu solución. Las propuestas incluyen modelos y estrategias de comprobación. Consulta la [evidencia técnica](../VALIDACION-3.1.md) para conocer qué casos se ejecutaron realmente y qué sigue pendiente.

<a id="modulo-1"></a>

## 01–05

[Volver al enunciado](../EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Revisar capítulo 05](../capitulos/05-divide-el-programa-en-funciones.md).

- Define `int entradas(int paquetes, int capacidad) { return paquetes * capacidad; }` y guarda resultado en main.
- Compara `total >= 12`; recorre `for (int i = 1; i <= paquetes; ++i)` para imprimir filas.
- (2,5): total 10, no alcanza, dos filas. (3,4): 12, alcanza, tres filas. (0,8): 0, no alcanza, sin filas; (1,13): 13, alcanza, una fila. El resumen se imprime fuera del bucle.
- Si 12 no alcanza, revisa inclusión del límite; si cero genera una fila, registra valor inicial y condición.

### Implementación de referencia del módulo 1

Copia en un archivo independiente y compila con C17. La función resuelve el cálculo; el bucle de main comprueba todos los datos con la misma regla.

~~~c
#include <stdio.h>

int entradas(int paquetes, int capacidad) {
    return paquetes * capacidad;
}

void prueba(int paquetes, int capacidad) {
    int total = entradas(paquetes, capacidad);
    for (int i = 1; i <= paquetes; ++i) {
        printf("Fila %d\n", i);
    }
    if (total >= 12) {
        printf("Total %d: alcanza\n", total);
    } else {
        printf("Total %d: no alcanza\n", total);
    }
}

int main(void) {
    prueba(2, 5);
    prueba(3, 4);
    prueba(0, 8);
    prueba(1, 13);
    return 0;
}
~~~

En particular, sustituir `>=` por `>` debe cambiar la segunda clasificación, y acortar el bucle para omitir la última fila debe alterar el caso de un paquete. Guarda esos resultados como controles negativos, no como código final.

<a id="modulo-2"></a>

## 06–08

[Volver al enunciado](../EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Revisar capítulo 08](../capitulos/08-entiende-direcciones-punteros-y-duracion.md).

La suma inicial es 6. Con un arreglo `int estantes[] = {2, 4, 0};`, recorre con un índice menor que la cantidad de elementos. Una función `void ajustar(int *p, int cambio) { if (p != NULL) *p += cambio; }` recibe `&estantes[1]` y 3. Quedan {2, 7, 0}, suma 9; ajuste 0 sobre original deja {2,4,0}. Cambiar por copia deja 4 en vez de 7 y debe fallar. El ajuste no modifica el primero ni el tercero.

La etiqueta de siete bytes más salto y la de siete sin salto son válidas; ocho bytes y línea vacía se rechazan. Recupera el algoritmo de fgets del capítulo 07: reserva el terminador y comprueba el siguiente carácter si no hay salto en el búfer. Si tu resultado trunca una etiqueta, verifica qué sucede con el octavo byte antes de almacenar.

### Implementación de referencia del módulo 2

Guarda este programa como `caja.c` en una carpeta de prueba. Antes, recuerda el patrón de lectura del capítulo 07: el arreglo de ocho posiciones reserva una para el final de cadena; si el salto no cabe, `getchar()` permite distinguir un salto, fin de entrada u octavo byte. El operador `&` toma la dirección del segundo elemento, cuyo índice es 1. La prueba de ajuste cero usa un arreglo distinto para no mezclar experimentos. Los datos de entrada de este ejercicio son ASCII; el modelo limita bytes y rechaza el texto vacío, no valida todos los caracteres de una codificación.

<!-- modelo-critico:c-modulo-2:caja.c -->
~~~c
#include <stdio.h>
#include <string.h>

int total(const int estantes[], int n) {
    int suma = 0;
    for (int i = 0; i < n; ++i) suma += estantes[i];
    return suma;
}

void ajustar(int *p, int cambio) {
    if (p != NULL) *p += cambio;
}

void ficha(const int estantes[], int n) {
    for (int i = 0; i < n; ++i) printf("%d ", estantes[i]);
    printf("Total: %d\n", total(estantes, n));
}

int main(void) {
    char etiqueta[8];
    if (fgets(etiqueta, sizeof etiqueta, stdin) == NULL) {
        puts("Sin entrada o error de lectura");
        return 1;
    }

    char *salto = strchr(etiqueta, '\n');
    if (salto != NULL) {
        *salto = '\0';
    } else {
        int siguiente = getchar();
        if (ferror(stdin)) {
            puts("Error de lectura");
            return 1;
        }
        if (siguiente != '\n' && siguiente != EOF) {
            puts("Etiqueta demasiado larga");
            return 1;
        }
    }

    if (etiqueta[0] == '\0') {
        puts("Etiqueta vacia");
        return 1;
    }

    int estantes[] = {2, 4, 0};
    int sin_cambio[] = {2, 4, 0};
    printf("Etiqueta: %s\n", etiqueta);
    ficha(estantes, 3);
    ajustar(&estantes[1], 3);
    ficha(estantes, 3);
    ajustar(&sin_cambio[1], 0);
    ficha(sin_cambio, 3);
    return 0;
}
~~~

Compila con `gcc -std=c17 -Wall -Wextra -Wpedantic caja.c -o caja`. Ejecuta `./caja` para cada entrada y usa el caso sin salto de [07](../capitulos/07-lee-y-valida-texto-con-fgets.md). La etiqueta válida devuelve tres filas: `2 4 0 Total: 6`, `2 7 0 Total: 9`, `2 4 0 Total: 6`. Con ocho bytes o una línea vacía el programa termina antes de aceptar el ajuste. Si reemplazas índice 1 por 0, la suma aún podría ser 9 pero la ficha detectará que el primer estante cambió. El conteo de suma no basta: compara las tres posiciones.

<a id="modulo-3"></a>

## 09–11

[Volver al enunciado](../EVALUACIONES-ACUMULATIVAS.md#modulo-3) · [Revisar capítulo 11](../capitulos/11-lee-y-escribe-archivos-y-comprueba-errores.md).

Define `typedef struct { char nombre[40]; int cantidad; } Registro;` y una función de total en el encabezado. En su implementación recorre los dos registros; main verifica la reserva con `malloc(2 * sizeof *registros)` antes de usar, inicializa ambos, llama a la función y libera. El total es 6. Separa escritura del total en archivo candidato: abre con wx, comprueba el resultado de escribir y cerrar, reabre con r y compara contenido con 6. Si candidato preexiste, la apertura falla y CONSERVAR sigue intacto. Una ruta de directorio no puede abrirse como archivo candidato; registra fallo. Una variante con w en vez de wx sobreescribe CONSERVAR y debe fallar aunque el cálculo sea 6. Si cambia la cantidad de registros, comprueba límite y tamaño antes de reservar.

Una solución que utiliza un arreglo fijo es útil para comprobar el cálculo, pero no completa el requisito de memoria dinámica. Una ejecución correcta no demuestra por sí sola que la escritura resista un apagón. Registra la primera etapa que no coincidió y comprueba tras corregir.


### Implementación de referencia del módulo 3

Copia los tres archivos en un directorio nuevo, sin documentos reales. El encabezado declara la estructura y la firma como en el capítulo 09. La implementación calcula el total; `main` reserva dos registros con el límite y verificación del capítulo 10. Para inicializar cada registro se usa una variable de tipo `Registro` con el nombre y cantidad; asignar esa variable completa a una posición copia sus campos. `wx` es la apertura exclusiva vista en el capítulo 11: no se acepta un destino que ya exista. Al reabrir, `fgets` lee la línea y `strcmp(a,b)` devuelve cero cuando ambas cadenas son iguales (biblioteca `string.h`, una comprobación de texto). Con el conjunto fijo se espera el texto `Total: 6` y salto de línea. `fprintf` escribe al flujo, devuelve un valor negativo si falla y usa el formato %d ya conocido; `fgetc` lee un carácter del archivo y devuelve EOF al final o ante error. Comprobaremos además ferror y fclose, como en el capítulo 11. La conversión `(size_t)n` adapta la cantidad pequeña y positiva al tipo de tamaño que usa malloc.

**registro.h**

<!-- modelo-critico:c-modulo-3:registro.h -->
~~~c
#ifndef REGISTRO_H
#define REGISTRO_H

typedef struct {
    char nombre[40];
    int cantidad;
} Registro;

int total(const Registro registros[], int n);

#endif
~~~

**registro.c**

<!-- modelo-critico:c-modulo-3:registro.c -->
~~~c
#include "registro.h"

int total(const Registro registros[], int n) {
    int suma = 0;
    for (int i = 0; i < n; ++i) suma += registros[i].cantidad;
    return suma;
}
~~~

**main.c**

<!-- modelo-critico:c-modulo-3:main.c -->
~~~c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "registro.h"

int main(void) {
    int n = 2;
    if (n != 2) return EXIT_FAILURE; /* conjunto fijo de esta evaluacion */
    Registro *registros = malloc((size_t)n * sizeof *registros);
    if (registros == NULL) {
        fputs("No se pudo reservar\n", stderr);
        return EXIT_FAILURE;
    }

    Registro mesa = {"Mesa", 2};
    Registro silla = {"Silla", 4};
    registros[0] = mesa;
    registros[1] = silla;
    int suma = total(registros, n);
    free(registros);

    FILE *salida = fopen("resumen.txt", "wx");
    if (salida == NULL) {
        fputs("No se pudo crear resumen.txt\n", stderr);
        return EXIT_FAILURE;
    }
    int bien = fprintf(salida, "Total: %d\n", suma) >= 0;
    if (fclose(salida) == EOF) bien = 0;
    if (!bien) {
        fputs("Escritura incompleta\n", stderr);
        return EXIT_FAILURE;
    }

    FILE *entrada = fopen("resumen.txt", "r");
    if (entrada == NULL) return EXIT_FAILURE;
    char linea[80];
    bien = fgets(linea, sizeof linea, entrada) != NULL;
    if (bien && strcmp(linea, "Total: 6\n") != 0) bien = 0;
    if (bien && fgetc(entrada) != EOF) bien = 0;
    if (ferror(entrada)) bien = 0;
    if (fclose(entrada) == EOF) bien = 0;
    if (!bien) {
        fputs("Contenido no verificado\n", stderr);
        return EXIT_FAILURE;
    }
    printf("%s", linea);
    return EXIT_SUCCESS;
}
~~~

Compila con `gcc -std=c17 -Wall -Wextra -Wpedantic main.c registro.c -o resumen`. Si intentas solo `main.c`, la función total no se encuentra al enlazar. Ejecuta cada caso en una carpeta desechable distinta: (1) sin resumen.txt, (2) resumen.txt con CONSERVAR, (3) una carpeta llamada resumen.txt. El primero imprime Total: 6 y permite releer; los otros dos fallan sin utilizar el contenido anterior. Repetir el caso normal sin retirar la copia debe fallar por la apertura exclusiva. `fprintf` devuelve una cifra negativa si falla; `fgetc` devuelve EOF al final o ante error, por eso comprobamos también `ferror` y `fclose` del lector. La prueba de contenido vale para este conjunto fijo, no para cualquier cantidad. Una copia deliberada con `w` no cumple el requisito: no la ejecutes con datos reales. No afirmamos durabilidad física ni capacidad de manejar escrituras concurrentes más allá de la semántica de apertura exclusiva del entorno.
