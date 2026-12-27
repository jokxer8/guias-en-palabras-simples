# 05 · Lee el resultado de un comando con su código de salida

[Anterior](04-conecta-comandos-con-tuberias.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](06-escribe-tu-primer-guion-con-una-decision.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **tubería y texto visible** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`-F` literal, `-q` silencio; `<<<` entrega dato; `$?` cambia después de cualquier orden.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Dos órdenes no muestran nada. Una encontró el texto esperado y la otra no. ¿Cómo distinguirlas?

El capítulo 04 usaba `grep` para mostrar líneas. Aquí `-F` busca texto literal y `-q` calla la salida visible; `<<<` entrega la frase de la derecha al programa. Bash deja en `$?` el estado de la última orden, así que debes guardarlo antes de ejecutar otra. Predice si los dos `grep` pueden verse iguales en la terminal y aun así dejar estados distintos.

## ¿Por qué?

El silencio no indica por sí solo éxito ni fallo.

## ¿Para qué?

El código de salida es un número que deja el comando; en Bash, `0` suele indicar éxito y un valor distinto requiere interpretar la herramienta.

## ¿Cómo?

```text
Mismo texto visible: nada. Código 0: coincidencia. Código 1: sin coincidencia.
```

En una sesión Bash interactiva, ejecuta estas líneas. No crean ni modifican archivos.

```bash
grep -Fq 'verde' <<< 'verde y azul'
resultado=$?
printf 'Coincidencia: %s\n' "$resultado"

grep -Fq 'rojo' <<< 'verde y azul'
resultado=$?
printf 'Sin coincidencia: %s\n' "$resultado"
```

Guarda `$?` justo después de cada búsqueda: ejecutar otra orden antes de leerlo puede sustituirlo por el estado de esa otra orden.

## ¿Cuándo usarlo?

Cuando un guion necesita decidir según el resultado, no según lo que se imprimió.

## Comprueba el resultado

Obtienes `Coincidencia: 0` y `Sin coincidencia: 1`. En este ejemplo, `1` no significa que la herramienta se rompió. Elige una frase y dos palabras propias: una presente y otra ausente. Mantén las mismas opciones y anota qué código usarías para que un guion decida si encontró la palabra.

## Un paso más

Para GNU grep, `2` indica un error. En una tubería Bash suele devolver el estado del último comando; no lo interpretes como el resultado individual de cada tramo.

**Referencia:** [documentación oficial](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html).

**Verificación editorial:** práctica reproducida con datos desechables.

### Mapa de la idea · Estado de salida

Lee el recorrido sin asumir un resultado: Orden ejecutada → Código de salida → Interpretación → Decisión siguiente.

~~~mermaid
flowchart LR
 A["Orden ejecutada"] --> B["Código de salida"] --> C["Interpretación"] --> D["Decisión siguiente"]
~~~

## Comprueba tu autonomía

**Datos para las actividades:** Texto «verde y azul». Busca verde, rojo y, como caso documental, el archivo inexistente «no-existe.txt» en una carpeta temporal sin esa ruta.

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice el estado de una búsqueda que coincide, aunque no imprima. | Estado anotado inmediatamente después de la búsqueda y salida visible registrada por separado. |
| Intermedia · transfiere | Cambia solo la frase buscada y captura el estado inmediatamente. | Dos frases de búsqueda comparadas por texto y código, cambiando solo el patrón. |
| Difícil · decide | En dos consultas sin salida, diseña una evidencia que distinga coincidencia, ausencia y error de herramienta. | Demuestra tres condiciones diferentes con datos ficticios o casos documentados, distinguiendo estado de salida visible. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-05) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-05).

**Recuperación activa:**

- **24 horas:** Con «azul y gris», predice los estados de búsqueda silenciosa de gris y rojo, y qué sucede al guardar $? después de otra orden.
- **7 días:** Busca literalmente «cable» y luego «pantalla» en «cable y monitor» con las opciones silenciosas del capítulo. Guarda cada estado antes de imprimir la explicación. Entrega tabla de coincidencia, texto visible y código; cambia solo el patrón y comprueba que el silencio no distingue los casos.
- **30 días:** Un registro contiene `grep -Fq 'USB' <<< 'red local'; printf '%s\n' 'consulta terminada'; resultado=$?`. Predice qué estado queda guardado y a qué comando corresponde. Reordena las líneas para conservar el estado de búsqueda y repite con «red»; demuestra que un estado 1 por no coincidir no equivale a una herramienta rota.

[Contrasta estos dos repasos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#capítulo-05). Los plazos son orientativos y comienzan al estudiar esta lección. La recuperación del módulo tiene su propio calendario a partir del cierre de todo el tramo.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](06-escribe-tu-primer-guion-con-una-decision.md).
