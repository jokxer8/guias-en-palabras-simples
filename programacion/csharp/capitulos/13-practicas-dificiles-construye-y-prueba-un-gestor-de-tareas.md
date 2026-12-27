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

El modelo de solución agrega tres recursos equivalentes para simplificar las reglas que ya practicaste. `HashSet<int>` mantiene IDs sin repetición: Add devuelve false si el elemento ya existía. `FindIndex(t => t.Id == id)` entrega una posición o -1 si no encuentra. `lista[i] with { Lista = true }` crea un record nuevo copiando el anterior y cambiando solo esa propiedad; si prefieres puedes construir `new Tarea(lista[i].Id, lista[i].Titulo, true)`. `All` comprueba todos los elementos y `Single` exige encontrar exactamente uno; úsalo después de validar unicidad. Observa esta mínima prueba antes del gestor:

~~~csharp
var ids = new HashSet<int>();
Console.WriteLine(ids.Add(8));
Console.WriteLine(ids.Add(8));
~~~

Predice qué cambia en la segunda llamada y por qué esa respuesta detecta un duplicado. `throw` comunica un fallo de dato; en la rectificación InvalidDataException identifica el contrato de datos incumplido, JsonException identifica un JSON que no se puede interpretar. Las comprobaciones usan datos ficticios y el historial de fuentes intactas.

## ¿Por qué?
Un gestor local debe distinguir dos tareas con igual título. Un archivo dañado no es una lista nueva vacía.

## ¿Para qué?
Carga una lista JSON, valida cada ID y actualiza solo el indicado. Escribe y vuelve a leer una copia candidata. No sobrescribas el archivo de entrada si falla la lectura o si el ID no está.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Recorrido: Leer JSON, Completar por ID, Leer la copia](../assets/13-recorrido.svg)

</details>

### Recurso auxiliar: conservar el archivo original

Comparar una salida de consola con otra no demuestra integridad del archivo. Antes de probar el gestor, usa el explorador de archivos para copiar la fuente ficticia y renombra esa copia con un nombre como fuente-antes.json. No vuelvas a guardar esa copia en un editor. Tras ejecutar tu gestor, conserva fuente.json y fuente-antes.json en la misma carpeta; compáralos.

Si necesitas verificar igualdad exacta de bytes, puedes copiar los dos archivos a un proyecto de consola separado para ejecutar este recurso de comprobación. `File.ReadAllBytes` lee el contenido sin escribir; devuelve una lista fija (arreglo) de bytes, las unidades que representa el archivo. `SequenceEqual` compara cada byte en orden y también el tamaño. No modifica ninguno. Es un auxiliar preparado, no se exige construir de memoria este comparador.

~~~csharp
byte[] antes = File.ReadAllBytes("fuente-antes.json");
byte[] despues = File.ReadAllBytes("fuente.json");
Console.WriteLine(antes.SequenceEqual(despues));
~~~

Si falta un archivo no tienes una comparación válida; conserva ambos archivos y comprueba en qué carpeta ejecutas la consola. Usa solo datos ficticios. Puedes emplear el mismo procedimiento con un candidato preexistente que no deba cambiar, ajustando ambos nombres a sus copias de práctica.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | En una lista ficticia de IDs 2 y 3, ambos «Revisar» pendientes, diseña casos de cambio 2 y ausencia 9. | Predice cambio limitado al ID correcto y ausencia de escritura para identificador inexistente. |
| Intermedio | Construye variante de prueba con (22, «Revisar», false), (23, «Revisar», false), (24, «Enviar», true); modifica 23 a true, relee el candidato y compara cada estado original. | La relectura de la copia confirma el cambio único y compara todos los estados con la entrada. |
| Difícil | Aísla casos de IDs 22 repetidos en dos registros («A» y «B»), JSON roto {, candidato existente con texto «conservar», y variante válida del intermedio (solicita 23) en carpetas separadas; registra rechazo/salida y prueba integridad de fuente con lectura antes/después. | Documenta los cuatro escenarios y prueba que la fuente y el candidato preexistente no se sobrescriben. |

[Pistas progresivas](../practicas/13-pistas.md) · [Rectifica tus resultados](../practicas/13-rectifica-tu-solucion.md)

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
- **24 h:** Con IDs 31 y 32, ambos «Preparar» pendientes, prueba 31 y 99; predice cambios y escritura.
- **7 días:** Actualiza ID 32 entre (31 Preparar false,32 Preparar false,33 Entregar true), relee candidato y compara cada registro.
- **30 días:** Caso principal ID 32 válido, caso JSON roto {, duplicado ID 31, y candidato previo «no tocar». Comprueba que solo el válido escribe y ninguna fuente cambia.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

Para la evaluación acumulativa, entrega además una tabla de casos nuevos de los capítulos que acabas de combinar, y una explicación de los límites del proyecto. No uses el ejemplo resuelto como prueba de autonomía.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.


## Antes del siguiente módulo · evaluación acumulativa

Ya trabajaste diagnóstico JSON, cambio por ID único, relectura y protección de fuente. Demuestra estas capacidades sin mirar la rectificación antes de continuar: [resuelve la evaluación de los capítulos 11–13](../evaluaciones/EVALUACIONES.md#evaluacion-3). Usa la [rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Puedes utilizar apuntes de lecciones, pero anota toda ayuda; consultar la solución no cuenta como intento autónomo. Si no logras resolver, [refuerza el capítulo 12](12-practicas-intermedias-combina-listas-clases-y-archivos.md) y vuelve a intentar. No necesitas bloquear la navegación.

Este es el cierre del recorrido publicado; puedes volver al [índice](README.md) y elegir un refuerzo.
