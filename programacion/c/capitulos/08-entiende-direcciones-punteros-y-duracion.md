# 08 · Entiende direcciones, punteros y duración de los datos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-lee-y-valida-texto-con-fgets.md) · [Siguiente →](09-agrupa-datos-y-separa-archivos.md)

Una función debe aumentar las unidades anotadas en el inventario. Queremos que el dato original cambie, no solo una copia.

## Antes de seguir

Un puntero es un dato que contiene la dirección de otro dato. `&unidades` obtiene esa dirección; en una expresión, `*cantidad` permite leer o cambiar el entero que está ahí. No confundas ese `*` con la multiplicación de `cajas * unidades_por_caja`: su significado depende de cómo se usa. Predice qué cambia con una dirección válida y qué se conserva con `NULL`.

## ¿Por qué?

C pasa argumentos por valor. Si envías un número, la función recibe una copia del número. Si envías su dirección, recibe una copia de esa dirección.

## ¿Para qué?

Un puntero permite acceder al objeto existente mientras siga vivo y la dirección sea válida.

## ¿Cómo?

&unidades obtiene una dirección. En la declaración, int *cantidad dice que cantidad apunta a un int. Dentro de la función, *cantidad accede al número que vive en main. La comprobación de NULL evita tratar «sin dirección» como un dato válido.

![main: unidades = 12 → &unidades → función → +3 → unidades = 15](../assets/08-recorrido.svg)

```c
#include <stdio.h>

void sumar_unidades(int *cantidad, int adicionales)
{
    if (cantidad != NULL) {
        *cantidad += adicionales;
    }
}

int main(void)
{
    int unidades = 12;
    sumar_unidades(&unidades, 3);
    printf("Unidades: %d\n", unidades);
    sumar_unidades(NULL, 7);
    printf("Sin dirección: %d\n", unidades);
    return 0;
}
```

## ¿Cuándo usarlo?

Úsalo cuando una función debe modificar un dato que pertenece a quien la llama. Para un solo resultado sencillo, devolver el nuevo valor suele resultar más claro.

## Práctica: comprueba el resultado

Guarda el ejemplo como inventario.c; compílalo con `gcc -std=c17 -Wall -Wextra -pedantic inventario.c -o inventario` y ejecuta `./inventario`. Cambia 3 por 5 y vuelve a compilar.

<details>
<summary>Comprueba tu resultado</summary>

Primero aparecen 15 y 15; con el cambio, 17 y 17. La llamada con NULL no modifica nada.

</details>

## Un paso más

No guardes la dirección de una variable local para usarla después de que esa función termine. Un puntero distinto de NULL no garantiza que el objeto siga vivo. Aquí el ejercicio usa cantidades pequeñas y válidas.

**Fuente de consulta:** [WG14: borrador de C11, secciones 6.2.4 y 6.5.3.2](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).
