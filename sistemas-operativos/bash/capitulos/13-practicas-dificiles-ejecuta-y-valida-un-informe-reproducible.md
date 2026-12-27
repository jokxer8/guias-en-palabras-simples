# 13 · Prácticas difíciles: ejecuta y valida un informe reproducible

[Anterior](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **argumentos, estados y entradas** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Caso de prueba tiene datos, predicción, salida, aviso, código y fuente; reproducible no significa que cubra todo.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Una persona nueva tiene que confiar en el guion del capítulo 12. En vez de añadir otra función, vas a demostrar que funciona con nombres difíciles y que no entrega un informe a medias cuando falla.

Un **caso de prueba** combina una entrada concreta con resultados esperados. Escribe una tabla antes de ejecutar: escena, informe, avisos, código de salida y estado de la entrada. Aquí importa por separado que no haya informe parcial y que el archivo fuente se conserve; un estado de error no demuestra ninguna de las dos cosas.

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

## Comprueba tu autonomía

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice informe y estado para la entrada válida. | Tabla de entrada válida con informe previsto, código y resultado observado. |
| Intermedia · transfiere | Prueba la entrada sin salto final y el valor `08`; registra cómo se trata. | Caso sin salto final y cantidad con cero inicial; registra cómo procesa cada dato y compara con predicción. |
| Difícil · decide | Entrega matriz de repetición e inalterabilidad con caso inválido después de uno válido y sin argumentos. | Matriz válida/repetida, inválida tras válida y sin argumentos, con canales, estado y comparación del origen. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-13) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-13).

**Recuperación activa:** mañana, vuelve a explicar la diferencia entre argumentos, estados y entradas sin mirar. En siete días, modifica la ficha intermedia con otro dato y justifica el cambio. En treinta días, plantea un caso nuevo sobre esta tarea y comprueba si puedes decidir sin consultar la solución. Ajusta los intervalos a tu disponibilidad.

**Autoevaluación:** marca «sin ayuda», «una pista», «varias pistas», «consulté solución» o «solo lectura»; repite si todavía no puedes explicar el resultado.

**Cierre del tramo:** reúne la ficha de este capítulo con las de los capítulos anteriores. Cambia los datos ficticios y explica qué conocimientos necesitas combinar. Conserva evidencia y un límite de verificación para cada comprobación; no avances por cantidad de páginas leídas.
