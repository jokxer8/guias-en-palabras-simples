# Rectifica tu solución · 03

[Volver al capítulo](../capitulos/03-toma-decisiones-y-valida-texto-con-tryparse.md)


## Rectificación de los tres retos 3.0

TryParse convierte 7 y 0, no x. Aplica primero la conversión, luego los límites (incluidos). Para 5/6 y 1/9 los bordes correctos son 5 y 1,9; fuera de esos límites se rechaza. No dependas del valor out cuando la conversión falla.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/03-toma-decisiones-y-valida-texto-con-tryparse.md)
