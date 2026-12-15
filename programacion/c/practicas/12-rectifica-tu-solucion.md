# 12 · Rectifica tu solución

[Volver al capítulo](../capitulos/12-practicas-faciles-calcula-decide-y-repite.md)

## C1 · Total de tres compras

`int total(const int *p, size_t n) { int s=0; for(size_t i=0;i<n;++i) s+=p[i]; return s>=40 ? s-5 : s; }`. Esperados: 35, 39 y 0. Compila con avisos. Cubre capítulos 01–06.

## C2 · Ficha y memoria

Lee con un temporal de 17 posiciones, acepta hasta 15 y rechaza más; retira `\n` si aparece. Define la estructura e interfaz en `.h` si separas archivos. Usa `malloc(2 * sizeof *fichas)`, `fichas[1].puntos = 7` o una función que reciba `&fichas[1]`, y `free(fichas)` al terminar. Prueba nombre corto, 15 y 16; al cambiar la segunda ficha no cambia la primera. Cubre capítulos 07–10.

## C3 · Guarda el resultado

`fprintf(salida,"%d\n",35)` debe devolver un valor no negativo y `fclose(salida)` debe devolver cero. Reabre en modo lectura y verifica que el texto sea `35`. La entrada inexistente debe devolver error, no confundirse con un total igual a cero. Cubre capítulo 11.
