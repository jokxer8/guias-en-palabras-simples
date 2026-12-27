# C · Evaluaciones acumulativas por módulo

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/evaluaciones-acumulativas-rectificacion.md)

Estas evaluaciones no añaden capítulos; sirven para decidir si puedes continuar sin copiar. Antes de cada caso, registra una predicción, el resultado observado, el comando utilizado, el primer error encontrado y cuánta ayuda necesitaste. Utiliza una carpeta local desechable y cantidades pequeñas. No uses datos reales.

## Después de 01–05 · Venta de entradas para un taller

Una sala vende entradas en paquetes. Para cada entrega hay que calcular cuántas entradas se reciben (paquetes × entradas por paquete) y señalar si alcanza 12; después mostrar cuántas personas se atenderían si se abre una fila por cada paquete. Escribe una función de cálculo, un mensaje condicionado y un bucle de filas. No leas del teclado ni publiques el código fuera de tu carpeta.

**Datos:** (2 paquetes, 5 entradas), (3, 4), (0, 8). **Entrega:** programa, predicciones y tres resultados comprobados. **Aceptación:** cálculo correcto; límite incluido; cantidad de filas coincide con paquetes; cero no produce filas, pero sí el resumen. Justifica qué hace cada función y dónde empieza y termina el bucle.

## Después de 06–08 · Control de una caja de herramientas

Una caja tiene estantes de 2, 4 y 0 piezas. Una etiqueta de hasta siete bytes ASCII identifica la zona. Registra el total recorriendo un arreglo; después cambia el segundo estante a partir de un ajuste de +3 mediante una función que reciba su dirección. Ensaya la etiqueta con siete bytes, ocho, vacío y siete sin salto final, reutilizando la validación ya estudiada.

**Entrega:** fuente, tabla de cantidades antes/después, estado de cada entrada y explicación del límite. **Aceptación:** nunca lees fuera del arreglo ni aceptas etiqueta truncada; el primer y tercer estante se conservan; solo accedes a direcciones válidas mientras el objeto vive; no confundas longitud en bytes y caracteres.

## Después de 09–11 · Resumen de un club

Un club entrega dos registros ficticios: "Mesa",2 y "Silla",4. Define su estructura en un encabezado, calcula el total en una implementación aparte y llama desde main. Construye una versión con memoria dinámica para 2 registros, valida la reserva y libera al terminar. Escribe el total en un archivo candidato de prueba que no debe sobrescribir uno anterior, cierra y vuelve a leer. No uses archivos reales. Prueba luego un candidato que ya contenga la palabra CONSERVAR.

**Entrega:** encabezado, fuentes, instrucciones de compilación, salida normal y de rechazo, comprobaciones de archivo antes/después. **Aceptación:** suma correcta, dos archivos .c enlazados, reserva validada y liberada, error de apertura comunicado y archivo anterior intacto. No afirmes garantizar persistencia física por haber comprobado el cierre.

## Decide si avanzas

Marca cada módulo «resuelto solo», «con pistas», «con rectificación» o «pendiente de ejecución». Si no puedes explicar tu decisión, vuelve al capítulo concreto y repite con datos distintos al día siguiente; vuelve a combinar los conceptos en 7 días y a transferirlos a otro contexto dentro de 30 días. No equivale a una certificación.
