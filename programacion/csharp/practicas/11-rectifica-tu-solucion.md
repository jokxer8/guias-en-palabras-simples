# 11 · Rectifica tu solución

[Volver al capítulo](../capitulos/11-practicas-faciles-calcula-valida-y-muestra-resultados.md)

## S1 · Mínimo de despacho

"19" → Esperar, "20" y "21" → Despachar, "abc" y "-1" → Entrada inválida. Guarda estas comprobaciones junto al método. Cubre capítulos 01–05 y 10.

## S2 · Guarda tres tareas

Con (1, Leer, pendiente), (2, Leer, hecha), (3, Probar, pendiente), al buscar ID 2 obtienes la hecha y la consulta devuelve [1,3]. Serializa con `JsonSerializer.Serialize` y recupera con `JsonSerializer.Deserialize<List<Tarea>>`; verifica IDs y estados, no el formato exacto del JSON. Cubre capítulos 06–09.
