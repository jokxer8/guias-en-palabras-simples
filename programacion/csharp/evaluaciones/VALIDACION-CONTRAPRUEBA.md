# Contraprueba de diseño · C# · 27 de diciembre de 2026

[Encargos](EVALUACIONES.md) · [Rectificaciones](RECTIFICA-EVALUACIONES.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Qué se comprobó

En el corte de referencia `7db4ab418e021ae452104657e7a6e1896e89c356`, el módulo 2 enseñaba estabilidad al ordenar, pero el empate X1/X5 coincidía casualmente con el orden de ID. Una implementación con un tercer criterio indebido podía pasar. El módulo 3 exigía modificar únicamente el ID 22, pero su frase sobre 21 era ambigua. En el módulo 1 faltaba un valor interior aceptado; el capítulo 07 completaba ambas tareas de igual título y pedía explicar referencias antes de enseñarlas.

| Lugar | Regla | Caso que distingue la omisión | Resultado esperado |
|---|---|---|---|
| Módulo 1 | Admite todos los enteros de 0 a 12 | 5; segunda oportunidad 4 con meta 9 | Quedan 7 y 5 respectivamente. Rechazar los interiores pese a aceptar extremos incumple la regla. |
| Módulo 2, partida | Prioridad, título ordinal, empate conserva llegada | X1, X2, X3, X4, X5 | Vista X4, X3, X1, X5. Añadir ID por error todavía puede pasar. |
| Módulo 2, variante | La misma regla | X5, X2, X3, X4, X1 | Vista X4, X3, X5, X1; con ID como tercer criterio sale X4, X3, X1, X5. |
| Módulo 2, segunda oportunidad | Idéntico criterio | P2 Z(1), P3 A(1), P1 Z(1), P4 A(0 hecha) | Vista P3, P2, P1; añadir ID devuelve P3, P1, P2. |
| Módulo 3 | Completar solo por ID, no por título | Dos Solicitud, 21 y 22, y Entrega 23; solicitud 22 | 21:false, 22:true, 23:true. Afectar 21 o perder registros incumple. |
| Capítulo 07 | Igual título no implica igual instancia | Completar la primera A y B; tercera A se conserva | True, True, False. Completar por título A deja las dos A completas y falla. |
| Capítulo 08 | Estabilidad en LINQ sobre lista en memoria | Z1, A3, A2 | A3, A2, Z1. Con ID como tercera clave: A2, A3, Z1. |

## Evidencia reproducible de diseño

Se extrajeron registros literales de los Markdown y se contrastaron las reglas con el [verificador de diseño](verificar_diseno_contraprueba.py), ejecutado en Python 3.12.16/Linux; **30 comprobaciones de diseño** correctas. Entre ellas se distinguen las variantes solo extremos, límite superior exclusivo, contador sin filtro, omisión de segundo criterio, criterio indebido por ID, pérdida de identidad por clave de título, primera/todas las coincidencias por título e identidad incorrecta en el capítulo 07. Estos resultados reproducen los datos en otra implementación: **no compilan ni ejecutan C#**, no prueban operaciones reales de JSON/.NET ni observación de estudiantes.

Fuente técnica primaria: Microsoft Learn [Enumerable.OrderBy](https://learn.microsoft.com/es-es/dotnet/api/system.linq.enumerable.orderby?view=net-8.0), [Enumerable.ThenBy](https://learn.microsoft.com/es-es/dotnet/api/system.linq.enumerable.thenby?view=net-8.0) y [tipos de referencia](https://learn.microsoft.com/es-es/dotnet/csharp/language-reference/keywords/reference-types). La garantía de estabilidad que se usa corresponde a LINQ sobre colecciones en memoria, no a cualquier motor de consulta.

## Protocolo de ejecución pendiente en .NET

Con el SDK .NET 8 o posterior ya disponible (véase [preparación](../PREPARA-TU-ENTORNO.md)), abre un proyecto de consola nuevo por modelo del documento de rectificación. Registra versión, comando, archivo, entrada, resultado y estado de salida; no uses archivos reales. Comprueba los modelos publicados exactamente.

1. Módulo 1: ejecuta todos los casos de entrada y arreglos. Copia el proyecto para introducir solo-extremos, límite exclusivo o el contador que incrementa sin comprobar. El caso correspondiente debe fallar; restaura la solución y vuelve a comprobar. El resultado de la segunda oportunidad no se calcula a partir de la primera.
2. Módulo 2: en dos carpetas vacías ejecuta cada orden de llegada y recupera los archivos con `dotnet run -- leer` en un proceso distinto. En una tercera copia con el segundo conjunto, añade `.ThenBy(m => m.Id, StringComparer.Ordinal)` antes de ToList; compara el orden con el criterio de llegada. Ejecuta también una copia sin ThenBy por título y una con todos entregados. Conserva los cinco elementos de fuente y las tres duraciones; contrasta archivos y no solo la vista. Para probar JSON inválido, trabaja con una copia separada. La escritura de dos archivos no es una transacción: si el segundo fallo deja un primero nuevo, no declares conjunto recuperable.
3. Módulo 3: usa el modelo íntegro y el archivo fuente.json del encargo. Ejecuta ID 22, 99, lista vacía, fuente dañada, ID inválido, título vacío y duplicado en carpetas independientes. Tras guardar ID 22, compara los tres estados y el candidato reabierto; conserva los bytes de fuente antes y después. Para un candidato preexistente conserva sus bytes también; CreateNew debe rechazar la escritura. El [recurso de comparación del capítulo 13](../capitulos/13-practicas-dificiles-construye-y-prueba-un-gestor-de-tareas.md#recurso-auxiliar-conservar-el-archivo-original) explica cómo hacerlo. Comprueba una actualización incorrecta por título, restaura y repite.
4. Capítulo 07: comprueba las tres instancias con dos A y la variante con alias. Capítulo 08: ejecuta el bloque de las tres tarjetas exactamente y contrasta el tercero por ID.

**Pendiente:** SDK/compilador .NET ausente en el entorno de este corte; no se instalaron herramientas ni se accedió a equipos personales. Todas las ejecuciones de C# del corte siguen pendientes. La comprobación documental y el verificador de diseño no otorgan competencia ni sustituyen una observación pedagógica.
