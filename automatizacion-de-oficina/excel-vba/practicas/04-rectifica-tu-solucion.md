# 04 · Decisiones y arreglos · Rectifica tu solución

[← Capítulo](../capitulos/04-decisiones-y-arreglos.md) · [Pistas](./04-pistas.md)

Dentro de otro Sub declara `Dim lapices(1 To 3) As Long`, `Dim indice As Long`, `Dim minimo As Long`. Asigna 6, 1, 3; minimo = 3; elige primero indice = 2. Usa `If indice < LBound(lapices) Or indice > UBound(lapices) Then` para mostrar «Posición inválida»; `ElseIf lapices(indice) < minimo Then` para mostrar «Faltan lápices» y Else para «Existencia suficiente». Cierra End If y End Sub. Espera falta para 2, suficiencia para 3 y posición inválida para 0. Cambiar lapices(2) a 3 produce suficiencia.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.


## Rectificación de los tres retos 3.0

Segundo valor requiere reponer. Índices 0 y 4 inválidos; 3 suficiente. En último, 0 insuficiente, 5/2 suficientes, -1 inválido. Valida índice primero.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/04-decisiones-y-arreglos.md)
