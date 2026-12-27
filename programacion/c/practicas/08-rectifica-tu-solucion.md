# 08 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/08-entiende-direcciones-punteros-y-duracion.md) · [Pistas](08-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

void aumentar(int *p,int n){if(p!=NULL)*p+=n;} llamada con &puntuacion da 8; NULL no cambia nada.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Intermedia

void limpiar(int *p){if(p!=NULL)*p=0;} ambas pruebas terminan en cero; no se imprime desde la función.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Difícil

copia deja el original en 5; modifica con &n lo lleva a 8. Verifica que la variable siga viva y no retengas direcciones de locales terminadas.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.
