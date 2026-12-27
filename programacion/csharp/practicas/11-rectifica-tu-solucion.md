# 11 · Rectifica tu solución

[Volver al capítulo](../capitulos/11-practicas-faciles-calcula-valida-y-muestra-resultados.md)

## S1 · Mínimo de despacho

"19" → Esperar, "20" y "21" → Despachar, "abc" y "-1" → Entrada inválida. Guarda estas comprobaciones junto al método. Cubre capítulos 01–05 y 10.

## S2 · Guarda tres tareas

Con (1, Leer, pendiente), (2, Leer, hecha), (3, Probar, pendiente), al buscar ID 2 obtienes la hecha y la consulta devuelve [1,3]. Serializa con `JsonSerializer.Serialize` y recupera con `JsonSerializer.Deserialize<List<Tarea>>`; verifica IDs y estados, no el formato exacto del JSON. Cubre capítulos 06–09.


## Rectificación de los tres retos 3.0

11 espera; 12/13 autorizan; abc y -2 se rechazan. Claves 4,5,6 independientes pese a título igual. Valida cantidades primero, conserva identificadores y escribe solo admitidos en la copia.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/11-practicas-faciles-calcula-valida-y-muestra-resultados.md)
