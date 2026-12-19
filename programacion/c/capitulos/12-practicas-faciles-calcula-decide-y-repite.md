# 12 · Prácticas fáciles: calcula, decide y repite

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](11-lee-y-escribe-archivos-y-comprueba-errores.md) · Siguiente: capítulo 13 en el [Plan Maestro](../PLAN-MAESTRO.md)

![Datos de prueba → funciones pequeñas → resultados esperados](../assets/12-recorrido.svg)

## Antes de seguir

Trabaja por capas: primero calcula con datos escritos en el código, después valida la entrada y al final comprueba el archivo. Así no confundes un error de suma con uno de lectura. Escribe en papel la entrada que usarás para comprobar cada capa antes de mirar las pistas.

## ¿Por qué?
Un programa corto permite detectar si el error está en la lectura, el cálculo o el archivo.

## ¿Para qué?
Repasar la ruta completa sin inventar un proyecto grande.

## ¿Cómo?
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

### C1 · Total de tres compras
Crea `total` para recorrer un arreglo de precios enteros [12, 8, 20] y descontar 5 cuando la suma sea al menos 40. Comprueba un precio de 39 y un arreglo sin elementos.

### C2 · Ficha y memoria
Lee un nombre de hasta 15 caracteres ASCII de una línea preparada de práctica. Colócalo en una estructura `Ficha`; reserva un arreglo dinámico de dos fichas, copia dos valores y cambia por puntero la puntuación de la segunda a 7.

### C3 · Guarda el resultado
En una carpeta de práctica, escribe el total 35 en `total.txt`, ciérralo y léelo de nuevo. Prueba abrir un archivo de entrada que no existe.

## ¿Cuándo usarlo?
Cuando ya puedes compilar y leer un ejemplo en C.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md) · [Índice](README.md)

[WG14: biblioteca de C, §7.21 y §7.22](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)

[Siguiente: Prácticas intermedias: valida y organiza registros](13-practicas-intermedias-valida-y-organiza-registros.md)
