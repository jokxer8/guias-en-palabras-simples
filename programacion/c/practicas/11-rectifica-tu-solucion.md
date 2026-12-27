# 11 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/11-lee-y-escribe-archivos-y-comprueba-errores.md) · [Pistas](11-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Usa el ejemplo con entrada ficticia. Salida contiene ambas líneas, estado cero. Cierra ambos flujos y comprueba retorno.

**Si tu intento falla:** No abras salida en w porque borra un candidato existente; usa wx y verifica estado de apertura y cierre.

## Intermedia

Vacía crea copia vacía y éxito; ausente no crea copia y falla; preexistente falla y conserva CONSERVAR (contenido original exacto).

**Si tu intento falla:** Un archivo vacío abierto con éxito es caso válido; uno ausente no se abre. La copia existente debe conservar exactamente CONSERVAR.

## Difícil

Con búfer 64 lee 63+62 caracteres; salida de 125, idéntica al texto. Estado cero no prueba durabilidad física; documenta limitación.

**Si tu intento falla:** 63+62 bytes pueden formar dos bloques sin ser dos líneas. Comprueba longitud y contenido, no sumes lecturas como filas.

**Un intento nuevo sin consultar:** Copia dos líneas «Tiza» y «Pizarra» a archivo nuevo en carpeta ficticia; compara contenido. Conserva tu predicción y registra qué ocurrió.

Usa el [programa completo del capítulo 11](../capitulos/11-lee-y-escribe-archivos-y-comprueba-errores.md). En la carpeta desechable crea entrada.txt con exactamente 125 caracteres ASCII, por ejemplo 125 letras X, sin salto al final. Con búfer de 64 bytes, fgets guarda 63 caracteres como máximo más terminador. Lee por tanto 63, después 62, finalmente EOF; ambas lecturas se escriben mediante fputs sin quitar contenido. Coteja los 125 bytes después del cierre. Repite con copia.txt preexistente: falla la apertura wx antes de escribir y el contenido anterior se conserva. No sustituyas wx por w ni utilices archivos reales.
