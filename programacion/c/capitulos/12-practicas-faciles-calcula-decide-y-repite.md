# 12 · Prácticas fáciles: calcula, decide y repite

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](11-lee-y-escribe-archivos-y-comprueba-errores.md) · Siguiente: capítulo 13 en el [Plan Maestro](../PLAN-MAESTRO.md)

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Datos de prueba → funciones pequeñas → resultados esperados](../assets/12-recorrido.svg)

</details>

## Prepara el terreno

**Antes de comenzar:** Capítulos 01–11; repaso acumulativo, no introduzcas bibliotecas nuevas.

**Recupera sin mirar:** Sin mirar: predice acumulación de {2,3}, límite incluido y primer índice. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** Recupera int, if, for, funciones, índices, `struct`, puntero, `malloc`/`free` y modos de fichero usando los capítulos enlazados.

## Antes de seguir

Trabaja por capas: primero calcula con datos escritos en el código, después valida la entrada y al final comprueba el archivo. Así no confundes un error de suma con uno de lectura. Escribe en papel la entrada que usarás para comprobar cada capa antes de mirar las pistas.

## ¿Por qué?
Un programa corto permite detectar si el error está en la lectura, el cálculo o el archivo.

## ¿Para qué?
Repasar la ruta completa sin inventar un proyecto grande.

## Evaluación acumulativa: ejercicios originales de repaso

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.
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

## Evaluación acumulativa 3.0: tres casos nuevos

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Una cantina suma precios {4,3,8}.

**Entregable, restricciones y aceptación:** entrega función y prueba un precio cero adicional. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Una estructura de préstamo tiene nombre y número, cambia el número de la segunda ficha con puntero.

**Entregable, restricciones y aceptación:** prueba dos fichas iniciales 2 y 4, cambio a 7. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Escribe total de préstamos de {3,4} a un archivo nuevo, reabre y contrasta.

**Entregable, restricciones y aceptación:** prueba directorio separado con copia existente. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Un caso límite difiere del resultado, separa cálculo, datos y persistencia. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: rehace el reto fácil con datos distintos, sin mirar.
- En 7 días: combina la práctica intermedia con el concepto recuperado al inicio.
- En 30 días: resuelve un caso análogo al difícil, con otro contexto, y conserva la comparación.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).
