# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-filtra-objetos-y-exporta-csv.md)

Usa `Where-Object { $_.Cantidad -le 5 }` y añade `$releidos.Nombre` al final. Verifica `Filas: 2`; la lista de nombres debe mostrar Papel y Tijeras, en ese orden. Lápices no se exporta.


## Rectificación de los tres retos 3.0

X/Z pasan; A/B pasan. Con 0,5,6,10, tope5 devuelve 2, tope10 devuelve 4. Import-Csv lee texto; convierte cantidad al comparar numéricamente. No sobrescribas archivos.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/05-filtra-objetos-y-exporta-csv.md)
