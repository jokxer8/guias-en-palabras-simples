# Rectifica tu solución · capítulo 04

[← Regresa al capítulo](../capitulos/04-lee-directivas-de-presentacion-e-interaccion.md)

Compara solo después de intentar; registra tu autonomía.

## Práctica 1

A: señal presente y R1,R2; B: señal ausente y R3; C: señal presente y ninguna entrada. Una regla que dedujera activa del tamaño de lista fallaría en B y C; comprueba propiedades por separado. Alternativa: tabla de dos columnas. Reintento: activa=false con [] y activa=true con ['T1'].

## Práctica 2

Corrige a `sala.abierta = !sala.abierta`. Desde true, inicial visible, primera pulsa false/ausente, segunda true/presente. Desde false, una pulsa true/presente. La asignación fija false coincide solo en la primera transición desde true; no permite volver. Comprueba secuencia completa. Reintento: puerta.activa inicialmente false, tres pulsaciones: compara asignación fija true con inversión.

## Práctica 3

Original enlaza campo editor.nota: al escribir Nuevo y Final, pares titulo/nota Inicial/Nuevo e Inicial/Final. Cambia ng-model a editor.titulo; pares Nuevo/Pendiente y Final/Pendiente. El campo edita efectivamente la propiedad señalada por ng-model, distinta de la interpolación del título. Si solo cambias el párrafo, el defecto permanece e incumple conservar nota. Reintento: campos nombre='A' y comentario='B', edición de nombre mediante enlace erróneo comentario; conserva comentario al corregir y prueba N1 y N2.
