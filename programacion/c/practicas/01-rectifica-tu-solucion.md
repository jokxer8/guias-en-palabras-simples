# 01 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/01-compila-y-ejecuta-tu-primer-programa.md) · [Pistas](01-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Dentro de main: puts("Biblioteca abierta"); seguido de return 0;. Recompila; ambas ejecuciones muestran una sola línea.

**Si tu intento falla:** Si faltan comillas o punto y coma, la fuente no compila: restaura cada delimitador antes de abrir el binario.

## Intermedia

puts("Entrada"); puts("Salida");. La primera línea es Entrada y la segunda Salida; ninguna se junta porque puts añade salto.

**Si tu intento falla:** Dos llamadas a puts ya incluyen salto; no escribas literalmente \n dentro de un mensaje si no es necesario.

## Difícil

Compila A.c como avisoA y B.c como avisoB; ejecuta ambos. Cada programa muestra su propio texto, y una edición posterior no afecta al ejecutable hasta recompilar.

**Si tu intento falla:** Si cambiaste la fuente pero no el binario, ambas fechas y mensajes difieren: recompila con otro nombre y ejecuta la ruta correspondiente.

**Un intento nuevo sin consultar:** Un aviso de recepción dice «Mesa 2»; escribe un programa que lo muestre y compila una vez. Conserva tu predicción y registra qué ocurrió.

Escribe en A.c:
~~~c
#include <stdio.h>
int main(void) {
    puts("Antes");
    return 0;
}
~~~
En B.c cambia solo el texto a "Después" (o conserva dos mensajes propios claramente distintos). Usa `gcc -std=c17 -Wall A.c -o avisoA` y `gcc -std=c17 -Wall B.c -o avisoB`; ejecuta `./avisoA` y `./avisoB`. Edita A.c a "Editado", pero no recompiles todavía: avisoA debe seguir diciendo Antes. Luego recompila A.c con el mismo comando y repite. La tabla debe separar fuente y ejecutable, y coincidir con Antes/Después/Editado según la versión ejecutada.
