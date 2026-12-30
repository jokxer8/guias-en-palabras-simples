# Rectifica tu solución · capítulo 06

[← Regresa al capítulo](../capitulos/06-directivas-personalizadas-y-ngmodelcontroller.md)

No compares hasta entregar tu explicación.

## Práctica 1

A activa serieMayus y satisface ngModel; B activa pero falta la dependencia; C no activa esa directiva, y ngModel aparece por separado; D no activa porque la restricción solo permite atributo. No puedes concluir transformación con estas opciones sin conocer link. Reintento: registro puestoMayus y pareja puesto-mayus con/sin ng-model.

## Práctica 2

A: modelo inicial m4, vista inicial m4; al editar n5/p8, modelo N5/P8. B: modelo inicial m4, vista inicial M4; al editar n5/p8, modelo n5/p8. B cumple transformación al mostrar sin transformar al guardar. Un parser no altera el dato inicial por mostrarlo. Reintento: r2 inicial, editar u3/v5; explica los dos sentidos con esos nuevos datos.

## Práctica 3

El original transforma la vista inicial a A3 pero guarda b7/c9 al editar. Sustituye $formatters por $parsers; el valor guardado será B7/C9, nota Guardar en ambos. En ensayo independiente partiendo de a3/Guardar, editar solo nota a pendiente conserva código a3 y guarda pendiente sin transformación. El parser no modifica a3 antes de editar código; cambiar el texto visible de la plantilla no repara el modelo. Reintento: modelo k4, nota «Llegó», ediciones l8/m9 y ensayo de nota «salió»; traza el cambio mínimo.
