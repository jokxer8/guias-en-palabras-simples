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

**Datos para las actividades:** Partida: «pendiente: leer», «hecho: probar» y «pendiente: revisar». Cambia «hecho: probar» a «pendiente: probar». Nuevo conjunto: «pendiente: llamar», «hecho: pendiente», «hecho: enviar».

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice si una línea que empieza con «hecho: pendiente» pasa el filtro. | Predice y comprueba si el prefijo coincide; justifica con la posición del texto. |
| Intermedia · transfiere | Modifica un solo estado de una lista de tres tareas e informa cómo cambia el conteo. | Lista de tres tareas y los dos conteos, con un solo estado modificado entre ejecuciones. |
| Difícil · decide | Diseña una lista nueva con coincidencia al inicio y en el medio y compara selección frente a número. | Incluye ocurrencia inicial e interna en datos propios; guarda líneas elegidas y conteo por separado, sin archivos. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-04) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-04).

**Recuperación activa:**

- **24 horas:** Lista «hecho: pagar», «pendiente: revisar», «hecho: pendiente: llamar»: escribe qué línea admite ^pendiente: y cuántas cuenta.
- **7 días:** resuelve [el caso de recuperación del módulo 02](../EVALUACIONES-ACUMULATIVAS.md#recuperación-02) cuando hayas terminado el tramo (si aún no, repite primero la actividad de 24 horas).
- **30 días:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-02) cuando tengas sus requisitos; antes de terminar el tramo, conserva el repaso de 24 horas. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 02. Intenta [la evaluación acumulativa del módulo 02](../EVALUACIONES-ACUMULATIVAS.md#módulo-02) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-02) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](05-lee-el-codigo-de-salida.md).
