# 12 · Prácticas intermedias: resuelve búsquedas y cambios de datos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](11-practicas-faciles-explica-y-modifica-un-programa.md) · Siguiente: capítulo 13 en el [Plan Maestro](../PLAN-MAESTRO.md)

![Encuentra por ID → valida → modifica → ordena una copia](../assets/12-recorrido.svg)

## Antes de seguir

Un ID es la identidad del registro, no la posición que ocupa. Dibuja el vector antes de buscar y otra vez después del cambio; después dibuja por separado la vista que ordenarás. Con una búsqueda sin coincidencia, predice cuáles de esos dibujos deben quedarse iguales.

## ¿Por qué?
Buscar y cambiar son pasos distintos: una búsqueda fallida no debería mover tus datos.

## ¿Para qué?
Actualizar una colección y preparar una vista sin alterar el orden original.

## ¿Cómo?
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

### P3 · Actualiza por ID
En un vector de pares ID/cantidad [(30, 4), (10, 8), (20, 1)], cambia la cantidad de ID 10 a 5. Rechaza actualizar ID 99 y rechaza cantidades negativas sin tocar el vector.

### P4 · Genera un resumen reproducible
Ordena una copia de la colección anterior por cantidad descendente y por ID ascendente en empates. Prueba un empate cambiando también ID 20 a 5 y comprueba que el vector original no cambió de orden.

## ¿Cuándo usarlo?
Cuando los registros necesitan una identidad estable, incluso después de ordenarlos.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md) · [Índice](README.md)

[C++ Core Guidelines: recursos y duración](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rr-raii)

[Siguiente: Prácticas difíciles: construye un catálogo de lecturas](13-practicas-dificiles-construye-un-catalogo-de-lecturas.md)
