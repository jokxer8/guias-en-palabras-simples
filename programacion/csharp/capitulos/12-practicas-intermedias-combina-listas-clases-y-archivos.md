# 12 · Prácticas intermedias: combina listas, clases y archivos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](11-practicas-faciles-calcula-valida-y-muestra-resultados.md) · Siguiente: capítulo 13 en el [Plan Maestro](../PLAN-MAESTRO.md)

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Abre una copia JSON → valida el ID → actualiza o rechaza → relee](../assets/12-recorrido.svg)

</details>

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Qué diferencia hay entre JSON mal formado y datos que rompen una regla? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** No hagas escritura antes de decidir; usa una copia de entrada y otra de candidato; ID único identifica la fila. Comprueba el resultado leyendo el archivo candidato, no solo la consola.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

Una lista JSON vacía `[]` es un dato válido; un archivo sin contenido no representa esa lista. Dibuja tres pasos separados: leer, validar y decidir si escribes. Para cada entrada del reto, predice en qué paso se detiene o qué dato único debería cambiar.

## ¿Por qué?
Que un archivo se pueda leer no significa que sus datos respeten tus reglas.

## ¿Para qué?
Cambiar una colección persistente sin convertir un error en datos perdidos.

## ¿Cómo?
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Lista 11,12 con mismo título: localiza ID 12 y anota qué debe cambiar. | Identifica el registro por ID, no por título, y deja constancia de qué debe permanecer. |
| Intermedio | Actualiza copia de tres IDs 11,12,13 solo en 12; prueba ID 999 y conserva la entrada. | La copia candidata modifica solo ID 12; con 999 no se escribe y la fuente queda intacta. |
| Difícil | Somete la lectura a [], vacío, { y dos IDs 11; registra cuáles pasan sintaxis y cuáles pasan regla sin crear una salida encima. | Distingue sintaxis JSON, lista válida vacía y regla de IDs; conserva el archivo fuente en los cuatro casos. |

[Pistas progresivas](../practicas/12-pistas.md) · [Rectifica tus resultados](../practicas/12-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. No hagas escritura antes de decidir. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### S3 · Marca completa una tarea
Lee una copia de prueba con tareas (1, Revisar, pendiente), (2, Enviar, hecha), (3, Revisar, pendiente). Cambia solo ID 3. Si ID 99 no aparece, informa y no reescribas el archivo.

### S4 · Distingue un archivo vacío de una lista vacía
Ejecuta la lectura con `[]`, un archivo de cero bytes, `{` y un JSON con dos IDs iguales. El programa debe distinguir los casos sin crear un catálogo nuevo encima.

## ¿Cuándo usarlo?
Cuando un programa de consola debe editar y recuperar su estado.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md) · [Índice](README.md)

[Microsoft: LINQ en C#](https://learn.microsoft.com/es-es/dotnet/csharp/fundamentals/statements/linq) · [JSON en .NET](https://learn.microsoft.com/es-es/dotnet/standard/serialization/system-text-json/how-to)

[Siguiente: Prácticas difíciles: construye y prueba un gestor de tareas](13-practicas-dificiles-construye-y-prueba-un-gestor-de-tareas.md)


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
