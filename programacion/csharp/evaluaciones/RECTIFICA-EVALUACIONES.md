# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

## Módulo 1 · Una colecta de libros
**Resolución razonada:** TryParse decide conversión, después if verifica 0 ≤ recogidas ≤ 12. El método devuelve meta-recogidas: 12 con 0, 0 con 12; 13 y -1 rechazados por rango; abc y vacío por conversión. foreach suma los dos true; presenta 2 de 4, total obtenido de Length. Distingue error de regla y de texto.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 2 · Un préstamo de material
**Resolución razonada:** X1 duración 0, X2 ausente, X3 8. Filtra no entregados: X3 primero (prioridad 1), X1 después (2); X2 no aparece, pero permanece en los datos. Serializa en carpeta desechable, reabre y verifica los tres IDs y estados. JSON inválido se rechaza sin escribir sobre él. Si se cambia la prioridad de X1 a 0, queda primero.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 3 · Gestor de solicitudes de taller
**Resolución razonada:** ID 21 permanece false, 22 cambia a true y 23 permanece true. 99 no escribe. Vacío y roto fallan lectura, repetición falla regla de datos. Candidato preexistente debe mantenerse. Valida datos antes de escribir, usa CreateNew y relee candidato. No certifica escrituras concurrentes ni producción.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.
