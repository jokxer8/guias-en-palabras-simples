# 13 · Prácticas difíciles: construye y prueba un gestor de tareas

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Qué diferencia hay entre leer, validar y escribir? Por qué no se usa el título como ID? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** CreateNew crea un archivo que debe no existir; un candidato previo es motivo de rechazo, no permiso para sobrescribir. Distingue archivo fuente y candidato; verifica cada intento en una carpeta nueva.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

Antes de diseñar el gestor, define tres verificaciones separadas: entrada válida sin IDs repetidos, cambio limitado al ID pedido y lectura de la copia candidata. Si falla la primera o no encuentras el ID, escribe qué archivos deben quedar intactos; ese resultado también es una prueba.

## ¿Por qué?
Un gestor local debe distinguir dos tareas con igual título. Un archivo dañado no es una lista nueva vacía.

## ¿Para qué?
Carga una lista JSON, valida cada ID y actualiza solo el indicado. Escribe y vuelve a leer una copia candidata. No sobrescribas el archivo de entrada si falla la lectura o si el ID no está.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Recorrido: Leer JSON, Completar por ID, Leer la copia](../assets/13-recorrido.svg)

</details>

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | En una lista ficticia de IDs 2 y 3, ambos «Revisar», diseña casos de cambio 2 y ausencia 9. | Predice cambio limitado al ID correcto y ausencia de escritura para identificador inexistente. |
| Intermedio | Construye variante de prueba con IDs 22,23,24; modifica 23, relee el candidato y compara cada estado original. | La relectura de la copia confirma el cambio único y compara todos los estados con la entrada. |
| Difícil | Aísla casos de datos repetidos, JSON roto, candidato existente y válido en carpetas separadas; registra rechazo/salida y prueba integridad de fuente con lectura antes/después. | Documenta los cuatro escenarios y prueba que la fuente y el candidato preexistente no se sobrescriben. |

[Pistas progresivas](../practicas/13-pistas.md) · [Rectifica tus resultados](../practicas/13-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. CreateNew crea un archivo que debe no existir. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Tareas con el mismo título

Al completar el ID 8, el ID 7 sigue pendiente aunque ambos se llamen Revisar. [] es una lista válida sin elementos; un archivo de cero bytes, JSON roto e IDs repetidos se rechazan.

Antes de programar, escribe las entradas y el resultado que esperas. Después ejecuta la solución con datos de prueba. Cambia una entrada y anticipa qué debe ocurrir sin alterar el caso original.

## ¿Cuándo usarlo?
Usa .NET 8 o posterior en una carpeta de prueba vacía. CreateNew no sobrescribe un candidato previo. El ejemplo no implementa escrituras simultáneas ni sustituye el archivo real.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/13-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/13-rectifica-tu-solucion.md)

[Referencia oficial](https://learn.microsoft.com/es-es/dotnet/standard/serialization/system-text-json/deserialization)

[Anterior](12-practicas-intermedias-combina-listas-clases-y-archivos.md) · [Volver a Programación](../../README.md)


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
