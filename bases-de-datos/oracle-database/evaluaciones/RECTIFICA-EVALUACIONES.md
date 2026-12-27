# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

## Módulo 1 · Registro ficticio de visitas
**Resolución razonada:** Importe 300; fecha 2027-03-01 con formato ISO. Define PK, NOT NULL y CHECK; secuencia produce dos IDs distintos, no prometas correlatividad. Cantidad cero válida, negativa inválida; ID repetido viola PK y actividad NULL viola NOT NULL. Verifica dos filas válidas.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 2 · Registro de inscripciones a clubes
**Resolución razonada:** INNER 3 filas, LEFT 4 (Lectura sin inscripción), Arte promedio 7, Debate 4. Ventana conserva detalle y ordena por cupos/ID. Tras rollback a marca quedan 101=9,102=6; rollback total restaura 101=8,102=6. Bloque PL/SQL calcula subtotal 12 y total 14; no crea tabla.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.
