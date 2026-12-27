# 10 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/10-maneja-memoria-dinamica.md) · [Pistas](10-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

int *p=malloc(2*sizeof *p); comprueba p; p[0]=3;p[1]=7; suma 10; free(p). Maneja fallo con EXIT_FAILURE.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Intermedia

Para 1 y 4 obtienes último 10 y 40 con la regla del ejemplo; 0,101 se rechazan sin malloc.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Difícil

Resultados 2,12,10100; 0 rechazado. Conserva el único free posterior al uso, no afirmes probar fallo malloc si no lo provocaste.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.
