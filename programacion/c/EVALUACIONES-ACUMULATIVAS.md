# C · Evaluaciones acumulativas por módulo

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/evaluaciones-acumulativas-rectificacion.md)

Estas evaluaciones no añaden capítulos; sirven para decidir si puedes continuar sin copiar. Antes de cada caso, registra una predicción, el resultado observado, el comando utilizado, el primer error encontrado y cuánta ayuda necesitaste. Utiliza una carpeta local desechable y cantidades pequeñas. No uses datos reales.

<a id="modulo-1"></a>

## Después de 01–05 · Venta de entradas para un taller

[Regresar al capítulo 05](capitulos/05-divide-el-programa-en-funciones.md) · [Refuerzo desde 01](capitulos/01-compila-y-ejecuta-tu-primer-programa.md) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-1) · [Continuación recomendada](capitulos/06-guarda-datos-con-arreglos-y-cadenas.md).


Una sala vende entradas en paquetes. Para cada entrega hay que calcular cuántas entradas se reciben (paquetes × entradas por paquete) y señalar si alcanza 12; después mostrar cuántas personas se atenderían si se abre una fila por cada paquete. Escribe una función de cálculo, un mensaje condicionado y un bucle de filas. No leas del teclado ni publiques el código fuera de tu carpeta.

**Datos:** (2 paquetes, 5 entradas), (3, 4), (0, 8) y (1,13). **Entrega:** programa, predicciones y cuatro resultados comprobados; una prueba deliberada con > en lugar de >= debe fallar para (3,4), y omitir la última fila debe detectarse con (1,13). **Aceptación:** cálculo correcto; límite incluido; cantidad de filas coincide con paquetes; cero no produce filas, pero sí el resumen. Justifica qué hace cada función y dónde empieza y termina el bucle.

<a id="modulo-2"></a>

## Después de 06–08 · Control de una caja de herramientas

[Regresar al capítulo 08](capitulos/08-entiende-direcciones-punteros-y-duracion.md) · [Refuerzo desde 06](capitulos/06-guarda-datos-con-arreglos-y-cadenas.md) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-2) · [Continuación recomendada](capitulos/09-agrupa-datos-y-separa-archivos.md).


Una caja tiene estantes de 2, 4 y 0 piezas. Una etiqueta de hasta siete bytes ASCII identifica la zona. Registra el total recorriendo un arreglo; después cambia el segundo estante a partir de un ajuste de +3 mediante una función que reciba su dirección. Ensaya la etiqueta con siete bytes, ocho, vacío y siete sin salto final, reutilizando la validación ya estudiada.

**Entrega:** fuente, tabla de cantidades antes/después, estado de cada entrada y explicación del límite. Prueba además un ajuste de 0; si una variante modifica el primer estante en vez del segundo, la tabla de tres posiciones debe detectarlo; si acepta ABCDEFGH truncada, falla la prueba aunque el total sea correcto. **Aceptación:** nunca lees fuera del arreglo ni aceptas etiqueta truncada; el primer y tercer estante se conservan; solo accedes a direcciones válidas mientras el objeto vive; no confundas longitud en bytes y caracteres.

<a id="modulo-3"></a>

## Después de 09–11 · Resumen de un club

[Regresar al capítulo 11](capitulos/11-lee-y-escribe-archivos-y-comprueba-errores.md) · [Refuerzo desde 09](capitulos/09-agrupa-datos-y-separa-archivos.md) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-3) · [Continuación recomendada](capitulos/12-practicas-faciles-calcula-decide-y-repite.md).


Un club entrega dos registros ficticios: "Mesa",2 y "Silla",4. Define su estructura en un encabezado, calcula el total en una implementación aparte y llama desde main. Construye una versión con memoria dinámica para 2 registros, valida la reserva y libera al terminar. Escribe el total en un archivo candidato de prueba que no debe sobrescribir uno anterior, cierra y vuelve a leer. No uses archivos reales. Prueba luego un candidato que ya contenga la palabra CONSERVAR y una ruta que sea un directorio existente (ambas en carpetas de prueba). Nunca truncar un candidato existente aunque la suma sea correcta.

**Entrega:** encabezado, fuentes, instrucciones de compilación, salida normal y de rechazo, comprobaciones de archivo antes/después. **Aceptación:** suma correcta, dos archivos .c enlazados, reserva validada y liberada, error de apertura comunicado y archivo anterior intacto. No afirmes garantizar persistencia física por haber comprobado el cierre.

## Decide si avanzas

Marca cada módulo «resuelto solo», «con pistas», «con rectificación» o «pendiente de ejecución». Si no puedes explicar tu decisión, vuelve al capítulo concreto y repite con datos distintos al día siguiente; vuelve a combinar los conceptos en 7 días y a transferirlos a otro contexto dentro de 30 días. No equivale a una certificación.

**Evaluación acumulativa:** utiliza la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) de 100 puntos; 80 es un umbral orientativo solo si se cumplen los requisitos esenciales. Registra autonomía formativa por separado (0–4) y entorno pendiente; una nota no reemplaza prueba independiente.
