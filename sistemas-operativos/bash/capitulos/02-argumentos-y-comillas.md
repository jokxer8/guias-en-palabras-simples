# 02 · Mantén juntas las palabras con comillas

[← Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Anterior: tu primer comando](01-que-es-bash.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **formato y argumento** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Un espacio sin comillas separa palabras; comillas simples preservan caracteres literalmente; `[ ]` en la salida del ejemplo son texto, no una condición.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

**Meta:** predecir cuántos trozos de texto recibe un comando según uses o no comillas.

## Antes de empezar

Si escribes `dos palabras`, tú ves una frase, pero Bash puede entregarle al comando dos datos separados. Cada dato se llama **argumento**. Vas a usar comillas simples para que Bash mantenga las dos palabras juntas y `printf` para comprobar lo que recibió. Los corchetes de la salida sirven para contar: un par por cada dato.

## Una frase puede llegar como uno o dos datos

**¿Por qué?** Para ti «dos palabras» es una frase. Sin comillas, Bash interpreta el espacio como separación entre dos palabras de la orden.

**¿Para qué?** Las comillas te ayudan a pasar una frase o un nombre de archivo con espacios como un solo dato.

**¿Cómo?** En una sesión Bash como la del capítulo 01, ejecuta las dos líneas. El formato rodea cada texto con corchetes para ayudarte a verlo; no modifica archivos.

~~~bash
printf '[%s]\n' dos palabras
printf '[%s]\n' 'dos palabras'
~~~

La primera línea le da a `printf` dos textos separados; repite el formato para el segundo. La segunda línea le da un solo texto.

| Entrada después del formato | Salida esperada |
|---|---|
| Sin comillas | «[dos]» y «[palabras]», en líneas separadas. |
| Con comillas | «[dos palabras]», en una sola línea. |

**¿Cuándo usarlo?** Cuando una frase, un título o un nombre de archivo con espacios debe tratarse como una sola pieza.

~~~mermaid
flowchart LR
 A["dos palabras"] -->|"sin comillas"| B["dos datos"]
 A -->|"con comillas"| C["un solo dato"]
~~~

**Comprueba:** predice la salida con «informe semanal» y repite la prueba con y sin comillas. Después diseña una orden que muestre dos etiquetas en dos líneas: `Sala Norte` en una y `pendiente` en otra. Comprueba que cada línea tiene un solo par de corchetes y explica por qué uno de los dos datos necesita comillas. Más adelante veremos por qué las comillas simples y dobles no siempre hacen lo mismo.

**Fuente:** [Comillas en el manual oficial de GNU Bash](https://www.gnu.org/software/bash/manual/html_node/Quoting.html).

[Siguiente: capítulo 03](03-guarda-un-valor-en-una-variable.md)

## Comprueba tu autonomía

**Datos para las actividades:** Compara «Sala Norte», «Plan anual» y últimamente las dos etiquetas «Aula Sur» y «listo», con printf '[%s]\\n'.

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice número de elementos de «Sala Norte» con y sin comillas. | Registra número de argumentos y líneas en dos invocaciones, antes y después de observar. |
| Intermedia · transfiere | Cambia el título a «Plan anual» y compara las dos salidas. | Dos ejecuciones con el título nuevo y diferencia comprobada al variar comillas. |
| Difícil · decide | Escribe una orden que produzca dos líneas: «Aula Sur» y «listo», sin juntar las dos etiquetas. | Orden con dos etiquetas distintas que compara líneas y límites de cada argumento; sin unión accidental. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-02) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-02).

**Recuperación activa:**

- **24 horas:** Para «Sala 5» y «cerrada», escribe dos invocaciones: una que imprima una etiqueta y otra que imprima ambas en dos líneas.
- **7 días:** resuelve [el caso de recuperación del módulo 01](../EVALUACIONES-ACUMULATIVAS.md#recuperación-01) cuando hayas terminado el tramo (si aún no, repite primero la actividad de 24 horas).
- **30 días:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-01) cuando tengas sus requisitos; antes de terminar el tramo, conserva el repaso de 24 horas. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 01. Intenta [la evaluación acumulativa del módulo 01](../EVALUACIONES-ACUMULATIVAS.md#módulo-01) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-01) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](03-guarda-un-valor-en-una-variable.md).
