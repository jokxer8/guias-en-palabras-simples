# 12 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/12-practicas-faciles-calcula-decide-y-repite.md) · [Pistas](12-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

int total=0; recorre los tres datos y retorna total. 15; con cero añadido sigue 15.

**Si tu intento falla:** Si la función imprime, no puedes reutilizar el total; devuelve 15 y verifica el cero extra sin alterar resultado.

## Intermedia

Con int *p=&fichas[1].cantidad y *p=7, primera queda 2 y segunda 7. Respeta longitud de nombre.

**Si tu intento falla:** Si usas el índice 0, cambias la primera ficha: apunta al segundo campo y verifica ambos.

## Difícil

Resultado 7; archivo nuevo con 7 y salto; existente se conserva y la apertura falla.

**Si tu intento falla:** No confundas validación del cálculo 7 con escritura: comprueba apertura wx, fprintf, cierre y lectura; otro candidato no se sobreescribe.

~~~c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    int prestamos[2] = {3,4};
    int total = prestamos[0] + prestamos[1];
    FILE *salida = fopen("candidato.txt", "wx");
    if (salida == NULL) return EXIT_FAILURE;
    int bien = fprintf(salida,"%d\n",total) >= 0;
    if (fclose(salida) != 0) bien = 0;
    if (!bien) return EXIT_FAILURE;
    FILE *entrada = fopen("candidato.txt","r");
    if (entrada == NULL) return EXIT_FAILURE;
    char linea[16];
    if (fgets(linea,sizeof linea,entrada) == NULL) {
        fclose(entrada);
        return EXIT_FAILURE;
    }
    printf("%s",linea);
    if (fclose(entrada) != 0) return EXIT_FAILURE;
    return EXIT_SUCCESS;
}
~~~
En carpeta nueva, candidato.txt contiene 7 y salto; compara contenido después de cerrar. En carpeta separada con candidato existente, retorna fallo sin modificarlo. El total correcto no prueba que se guardó: conserva evidencia del archivo reabierto y del rechazo.

## Rectificación del ejercicio anterior (archivo conservado)

# 12 · Rectifica tu solución

[Volver al capítulo](../capitulos/12-practicas-faciles-calcula-decide-y-repite.md)

## C1 · Total de tres compras

`int total(const int *p, size_t n) { int s=0; for(size_t i=0;i<n;++i) s+=p[i]; if(s>=40) return s-5; return s; }`. Esperados: 35, 39 y 0. Compila con avisos. Cubre capítulos 01–06.

## C2 · Ficha y memoria

Lee con un temporal de 17 posiciones, acepta hasta 15 y rechaza más; retira `\n` si aparece. Define la estructura e interfaz en `.h` si separas archivos. Usa `malloc(2 * sizeof *fichas)`, `fichas[1].puntos = 7` o una función que reciba `&fichas[1]`, y `free(fichas)` al terminar. Prueba nombre corto, 15 y 16; al cambiar la segunda ficha no cambia la primera. Cubre capítulos 07–10.

## C3 · Guarda el resultado

`fprintf(salida,"%d\n",35)` debe devolver un valor no negativo y `fclose(salida)` debe devolver cero. Reabre en modo lectura y verifica que el texto sea `35`. La entrada inexistente debe devolver error, no confundirse con un total igual a cero. Cubre capítulo 11.

**Un intento nuevo sin consultar:** Suma precios [2,9,0] desde una función. Conserva tu predicción y registra qué ocurrió.
