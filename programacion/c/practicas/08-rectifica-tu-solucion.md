# 08 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/08-entiende-direcciones-punteros-y-duracion.md) · [Pistas](08-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

void aumentar(int *p,int n){if(p!=NULL)*p+=n;} llamada con &puntuacion da 8; NULL no cambia nada.

**Si tu intento falla:** No hagas *p antes de comprobar p != NULL; en el caso nulo no hay objeto accesible que modificar.

## Intermedia

void limpiar(int *p){if(p!=NULL)*p=0;} ambas pruebas terminan en cero; no se imprime desde la función.

**Si tu intento falla:** Asignar p=NULL cambia la copia del puntero, no el entero; usa *p=0 después de verificar dirección.

## Difícil

copia deja el original en 5; modifica con &n lo lleva a 8. Verifica que la variable siga viva y no retengas direcciones de locales terminadas.

**Si tu intento falla:** Pasar int por valor solo cambia copia; la dirección del objeto vivo permite cambiar 5 a 8, no retengas dirección de variable local terminada.

**Un intento nuevo sin consultar:** Aumenta int puntos=10 en 3 mediante puntero y muestra resultado; prueba puntero NULL. Conserva tu predicción y registra qué ocurrió.

~~~c
#include <stdio.h>
void copia(int n) {
    n += 3;
    printf("Dentro: %d\n", n);
}
void modifica(int *p) {
    if (p != NULL) *p += 3;
}
int main(void) {
    int primero=5, segundo=5;
    copia(primero);
    modifica(&segundo);
    printf("Originales: %d %d\n", primero, segundo);
    modifica(NULL);
    return 0;
}
~~~
Dentro: 8; Originales: 5 8. La copia del 5 desaparece al terminar copia. segundo sigue vivo dentro de main y su dirección permite escritura; NULL no se desreferencia.
