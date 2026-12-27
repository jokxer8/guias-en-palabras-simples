# 11 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/11-practicas-faciles-explica-y-modifica-un-programa.md) · [Pistas](11-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

2 y 0. No sumes 3+6; la respuesta es número de registros.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Intermedia

Tres títulos contados y error con archivo ausente. Anota estados.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Difícil

Oeste ausente; copia Este,Norte,Sur; original Sur,Norte,Este.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Rectificación del ejercicio anterior (archivo conservado)

# 11 · Rectifica tu solución

[Volver al capítulo](../capitulos/11-practicas-faciles-explica-y-modifica-un-programa.md)

## P1 · Control de existencias

`std::count_if` con `[](const Articulo& a){ return a.cantidad >= 5; }` da 2 y 0, respectivamente. Un bucle con contador da lo mismo. Separa declaración en `.hpp`, implementación en `.cpp` y compila con avisos. Cubre capítulos 01–07 y 09.

## P2 · Archivo de prueba

Comprueba el flujo al abrir; recorre con `std::getline` y convierte cada línea con `std::istringstream`, rechazando caracteres sobrantes tras espacios. Al salir comprueba que terminó por fin de archivo y sin `bad()`. El total válido es 12; los otros archivos deben dar errores distintos. El destructor de `ifstream` cierra el archivo al salir del ámbito. Cubre capítulos 08 y 10.
