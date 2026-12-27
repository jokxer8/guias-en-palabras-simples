# 13 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/13-practicas-intermedias-valida-y-organiza-registros.md) · [Pistas](13-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

4 y 0 válidos; vacío rechazado. Orden ascendente 0,4. Usa strtol y endptr como en capítulo.

**Si tu intento falla:** Si fin==s no se leyó un dígito: vacío no puede interpretarse como cero; comprueba el fin de conversión.

## Intermedia

1000 y 2 válidos; orden 2,1000; tres rechazos. Revisa errno y endptr.

**Si tu intento falla:** strtol puede leer prefijo 9 en 9x: exige fin en nulo y rango 0–1000; luego ordena solo válidos.

## Difícil

Primer lote 1,3,3 sin rechazo; segundo 1,3 con un rechazo; conserva entradas originales.

**Si tu intento falla:** Un duplicado numérico válido no es error de texto: no uses deduplicación; 3x falla porque deja caracteres sin leer.

## Rectificación del ejercicio anterior (archivo conservado)

# Rectifica tu solución · Registros de un taller

[Volver al enunciado](../capitulos/13-practicas-intermedias-valida-y-organiza-registros.md) · [Volver a las pistas](./13-pistas.md)

Con 12, -4, 9x, 2 y 0 deben quedar 0, 2 y 12; hay dos rechazos.

Compila con GCC en modo C17. Usa una carpeta de práctica propia.

```c
#include <assert.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>

static int leer(const char *s, int *salida) {
    char *fin;
    errno = 0;
    long n = strtol(s, &fin, 10);
    if (fin == s || *fin != '\0' || errno == ERANGE || n < 0 || n > 1000)
        return 0;
    *salida = (int)n;
    return 1;
}

static int comparar(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

int main(void) {
    const char *datos[] = {"12", "-4", "9x", "2", "0"};
    int limpios[5], n = 0, descartes = 0, v;
    for (int i = 0; i < 5; i++) {
        if (leer(datos[i], &v)) limpios[n++] = v;
        else descartes++;
    }
    qsort(limpios, (size_t)n, sizeof limpios[0], comparar);
    assert(n == 3 && descartes == 2);
    assert(limpios[0] == 0 && limpios[1] == 2 && limpios[2] == 12);
    assert(leer("1000", &v) && v == 1000);
    assert(!leer("1001", &v) && !leer("", &v));
    puts("Registros y límites: correctos.");
}
```

Esta solución trabaja con un lote en memoria; en un archivo real, primero elimina el salto de línea de cada registro y añade el número de fila a cada rechazo.

**Un intento nuevo sin consultar:** Con lote «5», «», «0» separa válidos y rechazos. Conserva tu predicción y registra qué ocurrió.
