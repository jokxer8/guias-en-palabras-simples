# 13 · Prácticas difíciles: ejecuta y valida un informe reproducible

[Anterior](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de seguir

Un **caso de prueba** combina una entrada concreta con resultados esperados. Escribe una tabla antes de ejecutar: escena, informe, avisos, código de salida y estado de la entrada. Aquí importa por separado que no haya informe parcial y que el archivo fuente se conserve; un estado de error no demuestra ninguna de las dos cosas.

Una persona nueva tiene que confiar en el guion del capítulo 12. En vez de añadir otra función, vas a demostrar que funciona con nombres difíciles y que no entrega un informe a medias cuando falla.

## ¿Por qué?

Un informe puede verse correcto en una prueba y aun así perder datos con una ruta con espacios o después de una fila inválida.

## ¿Para qué?

Para pasar de «funcionó una vez» a una verificación que otra persona pueda repetir.

## ¿Cómo?

Copia el guion del capítulo 12 a una carpeta temporal. Prepara un TSV válido en una ruta con espacios, sin salto final y con `08` como cantidad. Prepara otro con una segunda fila inválida después de una válida y prueba también una llamada sin argumentos. Captura por separado el informe, los avisos y el código de salida. Ejecuta el caso válido dos veces y compara los resultados y la entrada original.

![Recorrido: Prepara casos, Captura tres salidas, Compara los datos](../assets/13-esquema.svg)

## ¿Cuándo usarlo?

Antes de compartir un guion que alguien podría reutilizar con otros nombres de archivo o alimentar a otro proceso.

## Comprueba tu resultado

Válido: dos ejecuciones con código 0, informe idéntico, total 10 y sin avisos. Inválido y sin argumento: código 2, aviso en la salida de errores y ningún informe parcial. El archivo original no cambia.

Intenta resolverlo primero. Si te atoras, abre [Pistas](13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible-pistas.md). Al terminar, abre [Rectifica tu solución](13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible-rectifica-tu-solucion.md) y compara tus evidencias.

## Un paso más

`$?` cambia con la siguiente orden. Guárdalo inmediatamente. Y no uses `> entrada.tsv` como destino del informe: el intérprete puede truncar ese archivo antes de arrancar el guion.

**Fuentes:** [Manual de Bash de GNU](https://www.gnu.org/software/bash/manual/bash.html#Exit-Status).
