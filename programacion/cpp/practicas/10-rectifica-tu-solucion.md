# 10 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/10-lee-archivos-y-trata-errores.md) · [Pistas](10-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Solo dos títulos y Lecturas: 2; una línea vacía no suma.

**Si tu intento falla:** Una línea vacía se omite, no se interpreta como título; valida !linea.empty().

## Intermedia

Vacío: total 0, éxito. Ausente: No se pudo abrir, estado 1.

**Si tu intento falla:** La apertura exitosa de vacío permite total cero; !entrada tras abrir señala ruta ausente.

## Difícil

Sin argumento estado 2. Con archivo válido, última línea cuenta aunque no termine en salto; vacía no cuenta; éxito en fin normal.

**Si tu intento falla:** Última línea sin salto todavía puede contener texto y contar; primero valida argc para no acceder a argumento ausente.

**Un intento nuevo sin consultar:** Lee «Luna», línea vacía, «Mar»; entrega dos títulos. Conserva tu predicción y registra qué ocurrió.

Usa el [código completo del capítulo 10](../capitulos/10-lee-archivos-y-trata-errores.md). Crea un archivo de prueba con Norte, una línea vacía y Sur sin salto final. Ejecuta el binario sin argumento: estado 2 y petición de archivo. Después pasa el nombre del archivo: Norte, Sur y Lecturas: 2 (estado 0). Si un programa suma 3, cuenta la línea vacía; si suma 1, descartó erróneamente la última línea sin salto. El código debe comprobar bad() y eof() antes de anunciar éxito.
