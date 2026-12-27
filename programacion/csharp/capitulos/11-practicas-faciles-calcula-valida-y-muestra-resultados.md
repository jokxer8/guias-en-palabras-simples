# 11 · Prácticas fáciles: calcula, valida y muestra resultados

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](10-prueba-reglas-del-programa.md) · [Siguiente →](12-practicas-intermedias-combina-listas-clases-y-archivos.md)

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Texto → conversión → regla → prueba](../assets/11-recorrido.svg)

</details>

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Recuerda TryParse, condición, lista y clave única. Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Organiza los casos en entrada, conversión, decisión y evidencia; antes de serializar verifica que cada ID identifique una tarea. No dependas del título como clave.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

Primero recupera la distinción del capítulo de `TryParse`: convertir texto no te dice si el número cumple el mínimo. En el segundo reto identifica la tarea por ID, no por su nombre. Escribe un caso para cada decisión y explica qué salida demuestra que funciona antes de mirar la solución.

## ¿Por qué?
Validar texto y calcular son tareas diferentes; dividirlas hace visible el error.

## ¿Para qué?
Repasar los fundamentos con resultados que puedas comparar.

## ¿Cómo?
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Despacho mínimo 12: casos 11,12,13,abc,-2; registra decisión. | Prueba los cinco valores y distingue espera, despacho y rechazo sin aceptar texto inválido. |
| Intermedio | Tres tareas de biblioteca con IDs 4,5,6, títulos iguales para dos y estado distinto; filtra pendientes y guarda en carpeta nueva. | Los IDs se conservan, los títulos iguales no se confunden y la lista se puede leer desde JSON. |
| Difícil | Combina ambos casos: una lista de pedidos etiquetados por ID con cantidades válidas, inválidas y de borde; crea informe de los admitidos y comprueba que los descartados no se mezclen. | El informe conserva IDs, admite únicamente cantidades válidas y documenta las decisiones rechazadas con sus entradas. |

[Pistas progresivas](../practicas/11-pistas.md) · [Rectifica tus resultados](../practicas/11-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Organiza los casos en entrada, conversión, decisión y evidencia. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### S1 · Mínimo de despacho
Lee las cantidades de ejemplo "19", "20", "21" y "abc" con `int.TryParse`. Muestra «Despachar» si se llega a 20 y «Esperar» cuando no llega; rechaza valores negativos.

### S2 · Guarda tres tareas
Crea objetos `Tarea` con ID, título y estado; ponlos en una lista, construye un diccionario por ID, filtra las pendientes mediante LINQ y guarda la lista en JSON en una carpeta de práctica. Reabre el archivo.

## ¿Cuándo usarlo?
Cuando construyes tu primer programa pequeño sin copiar uno entero.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md) · [Índice](README.md)

[Microsoft: LINQ en C#](https://learn.microsoft.com/es-es/dotnet/csharp/fundamentals/statements/linq) · [JSON en .NET](https://learn.microsoft.com/es-es/dotnet/standard/serialization/system-text-json/how-to)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** resuelve el reto fácil con datos nuevos, sin mirar notas.
- **7 días:** combina el reto intermedio con la operación del capítulo anterior (en el primero, repite desde preparación).
- **30 días:** plantea un caso diferente que requiera la misma regla; justifica por qué es adecuada y qué no resuelve.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

Para la evaluación acumulativa, entrega además una tabla de casos nuevos de los capítulos que acabas de combinar, y una explicación de los límites del proyecto. No uses el ejemplo resuelto como prueba de autonomía.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.
