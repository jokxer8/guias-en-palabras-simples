# 08 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/08-cuida-la-duracion-de-tus-objetos-con-raii.md) · [Pistas](08-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Con guardar(true), archivo contiene Ficha. Al salir de función se cierra; verifica estado con flush y lee.

**Si tu intento falla:** Cerrar por destructor no garantiza éxito de escritura: valida estado y lee nuevamente.

## Intermedia

Ambos archivos existen si apertura funciona, solo el primero tiene texto; segundo vacío. No confundas vacío con fallo.

**Si tu intento falla:** Ambos archivos pueden existir porque se abren antes de if; no confundas archivo vacío con error de apertura.

## Difícil

Directorio usado como archivo falla; archivo nuevo permite texto. Destructor libera recurso; cierre y durabilidad siguen siendo controles separados.

**Si tu intento falla:** Un directorio no es ruta de archivo regular: comprueba flujo antes de escribir; no transformes directorio en archivo.

**Un intento nuevo sin consultar:** Guarda «Ensayo» en archivo nuevo y reabre después de salir de la función. Conserva tu predicción y registra qué ocurrió.

Para el caso de ruta problemática, usa la función de escritura del [capítulo 08](../capitulos/08-cuida-la-duracion-de-tus-objetos-con-raii.md) en dos carpetas de prueba. Crea una carpeta con el mismo nombre que la ruta de archivo que la función espera, y llama a la operación: apertura no puede tratar directorio como archivo regular. En una carpeta nueva sin conflicto, llama al mismo código para crear el archivo de ensayo. Comprueba estado antes de escribir y después de flush, reabre y valida texto. No uses ficheros existentes; una apertura en modo escritura normal puede truncarlos. El destructor cierra el recurso, pero no convierte una apertura fallida en éxito.
