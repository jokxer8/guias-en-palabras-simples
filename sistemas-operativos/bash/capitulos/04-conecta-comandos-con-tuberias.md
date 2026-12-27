# 04 · Conecta entrada y salida con tuberías

[← Capítulo 03](03-guarda-un-valor-en-una-variable.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **variables y salida de printf** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`|` conecta salida normal con entrada; `^` ancla al comienzo; `wc -l` cuenta saltos de línea.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Tienes una lista de tareas. En vez de copiar las pendientes a otro archivo, deja que un comando entregue esos datos al siguiente.

Sigue una línea de principio a fin. `printf` genera texto; `grep` se queda con las líneas que encajan con una regla y `wc -l` cuenta las que recibe. En la regla `^pendiente:`, `^` exige el comienzo de la línea. Si una tarea se llama `hecho: antes estaba pendiente: revisar`, predice si el filtro la deja pasar antes de leer la práctica.

**Meta:** Filtra una lista y cuenta coincidencias sin crear archivos.  
**Antes de empezar:** Usa Bash y datos inventados. Este ejercicio no escribe archivos.

## 1. Pasa texto de un programa a otro

- **¿Por qué?** La salida normal de un comando puede convertirse en la entrada del siguiente.
- **¿Para qué?** Combinar herramientas pequeñas sin copiar resultados a mano.
- **¿Cómo?** El símbolo `|` conecta la salida normal del comando de la izquierda con la entrada normal del de la derecha.
- **¿Cuándo usarlo?** Cuando quieres seleccionar, contar u ordenar lo que produjo otro comando.

```mermaid
flowchart LR
    A["printf genera tres líneas"] --> B["grep conserva dos"] --> C["wc cuenta las líneas recibidas"]
```

**El recorrido en texto:** printf genera tres líneas → grep conserva dos → wc cuenta las líneas recibidas.

## Práctica

Primero mira qué líneas selecciona el filtro; después cuenta únicamente esas líneas.

```bash
printf '%s\n' 'pendiente: leer' 'hecho: probar' 'pendiente: revisar' | grep '^pendiente:'
printf '%s\n' 'pendiente: leer' 'hecho: probar' 'pendiente: revisar' | grep '^pendiente:' | wc -l
```

La primera orden muestra dos líneas; la segunda debe dar `2` (puede traer espacios al inicio). Inventa una lista donde solo un renglón empiece por `pendiente:` y otro mencione la misma palabra en mitad de la frase. Cambia los datos del ejemplo y comprueba que el contador vale 1. Explica por qué la otra línea no cuenta.

## Un paso más

Los mensajes de error no pasan por `|` de forma predeterminada. Un `0` del contador significa cero líneas recibidas, no demuestra que todo lo anterior se ejecutó correctamente.

**Fuente de consulta:** [Manual de GNU Bash](https://www.gnu.org/software/bash/manual/bash.html).

[Siguiente: 05 · Lee el resultado de un comando con su código de salida](05-lee-el-codigo-de-salida.md)

## Comprueba tu autonomía

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice si una línea que empieza con «hecho: pendiente» pasa el filtro. | Predice y comprueba si el prefijo coincide; justifica con la posición del texto. |
| Intermedia · transfiere | Modifica un solo estado de una lista de tres tareas e informa cómo cambia el conteo. | Lista de tres tareas y los dos conteos, con un solo estado modificado entre ejecuciones. |
| Difícil · decide | Diseña una lista nueva con coincidencia al inicio y en el medio y compara selección frente a número. | Incluye ocurrencia inicial e interna en datos propios; guarda líneas elegidas y conteo por separado, sin archivos. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-04) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-04).

**Recuperación activa:** mañana, vuelve a explicar la diferencia entre variables y salida de printf sin mirar. En siete días, modifica la ficha intermedia con otro dato y justifica el cambio. En treinta días, plantea un caso nuevo sobre esta tarea y comprueba si puedes decidir sin consultar la solución. Ajusta los intervalos a tu disponibilidad.

**Autoevaluación:** marca «sin ayuda», «una pista», «varias pistas», «consulté solución» o «solo lectura»; repite si todavía no puedes explicar el resultado.

**Cierre del tramo:** reúne la ficha de este capítulo con las de los capítulos anteriores. Cambia los datos ficticios y explica qué conocimientos necesitas combinar. Conserva evidencia y un límite de verificación para cada comprobación; no avances por cantidad de páginas leídas.
