# 11 · Rectifica tu solución

[Volver al capítulo](../capitulos/11-practicas-faciles-calcula-valida-y-muestra-resultados.md)

## S1 · Mínimo de despacho

"19" → Esperar, "20" y "21" → Despachar, "abc" y "-1" → Entrada inválida. Guarda estas comprobaciones junto al método. Cubre capítulos 01–05 y 10.

## S2 · Guarda tres tareas

Con (1, Leer, pendiente), (2, Leer, hecha), (3, Probar, pendiente), al buscar ID 2 obtienes la hecha y la consulta devuelve [1,3]. Serializa con `JsonSerializer.Serialize` y recupera con `JsonSerializer.Deserialize<List<Tarea>>`; verifica IDs y estados, no el formato exacto del JSON. Cubre capítulos 06–09.


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

Un método puede devolver texto: si !TryParse o n<0 devuelve «Inválida»; si n<12 «Espera»; caso contrario «Despacho». Los cinco casos: espera, despacho, despacho, inválida, inválida. Si 12 no despacha, revisa límite inclusivo. Variante 0 y 14.

### Intermedio

Crea lista de record con ID/título/estado y los tres registros definidos. Usa Where para filtrar pendientes 4 y 6; guarda fuente completa en una carpeta nueva y vuelve a leer. ID 5 sigue hecho aunque el título coincida. Si guardas vista en vez de lista fuente, perderás 5. Variante completar 4 y conservar dos Leer.

### Difícil

Recorre los seis pares ID/texto: P1 espera, P2=12 y P3=13 admitidos, P4 error de conversión, P5 negativo, P6 espera. Reusa la función de clasificación anterior por cada entrada y agrega solo admitidos a una lista nueva manteniendo su ID; el informe conserva los motivos de los demás. Si el informe solo tiene cantidades, no permite identificar pedidos descartados. Variante P3=11.

[Regresa al enunciado](../capitulos/11-practicas-faciles-calcula-valida-y-muestra-resultados.md).
