# 03 · Guarda un valor y úsalo con comillas

[← Capítulo 02](02-argumentos-y-comillas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: capítulo 04](04-conecta-comandos-con-tuberias.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **comillas y argumento** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

La asignación no lleva espacios alrededor de `=`; `$` expande variable; comillas dobles conservan espacios, las simples muestran literal.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Si escribes el nombre de un informe cinco veces, corregirlo luego da más trabajo. Puedes darle un nombre una sola vez: `titulo='Informe de práctica'` asigna una frase a la variable `titulo`, sin espacios a los lados del igual.

En el capítulo 02 usaste comillas para mantener una frase como un solo argumento. Aquí sirven además para decidir qué se imprime: con `"$titulo"`, Bash usa el valor completo; con `'$titulo'`, imprime los caracteres `$titulo` tal como están escritos.

**Meta:** Reutiliza una frase sin separar sus palabras.  
**Antes de empezar:** Usa Bash en tu entorno de práctica. No hacen falta archivos ni privilegios.

## 1. Guarda y recupera un texto

- **¿Por qué?** Cambiar un único valor es más fácil que perseguir varias copias de la misma frase.
- **¿Para qué?** Cambiar un dato en un solo lugar y conservar los espacios de una frase.
- **¿Cómo?** Escribe `nombre='valor'` sin espacios alrededor del igual. Para leerlo como un solo argumento, usa `"$nombre"`.
- **¿Cuándo usarlo?** Cuando el mismo valor aparece varias veces o puede cambiar.

```mermaid
flowchart LR
    A["Asigna el texto"] --> B["Léelo con comillas dobles"] --> C["Conserva los espacios"]
```

**El recorrido en texto:** Asigna el texto → Léelo con comillas dobles → Conserva los espacios.

## Práctica

Predice las dos líneas y ejecuta el ejemplo.

```bash
titulo='Informe de práctica'
printf 'Título: %s\n' "$titulo"
printf 'Literal: %s\n' '$titulo'
```

Comprueba que la primera línea imprime `Título: Informe de práctica` y la segunda `Literal: $titulo`. Ahora escribe un ejemplo propio que use la misma variable en un encabezado y en un pie. Cambia el título una sola vez y comprueba que se actualicen las dos líneas, sin volver a escribir la frase.

## Un paso más

Usa `"${titulo}_copia"` si quieres añadir texto pegado al nombre. Las llaves aclaran dónde termina el nombre de la variable.

**Fuente de consulta:** [Manual de GNU Bash](https://www.gnu.org/software/bash/manual/bash.html).

## Comprueba tu autonomía

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice diferencia entre `"$titulo"` y `'$titulo'`. | Dos predicciones y dos resultados que distinguen expansión de lectura literal. |
| Intermedia · transfiere | Cambia un título de práctica y úsalo dos veces sin repetir la frase en el código. | El título aparece en dos lugares con una sola asignación; registra el cambio al editar el valor. |
| Difícil · decide | Diseña una pequeña ficha con dos variables y muestra cada valor en una línea preservando espacios. | Dos variables independientes; dos líneas comprobadas y conservación literal de los espacios de cada valor. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-03) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-03).

**Recuperación activa:** mañana, vuelve a explicar la diferencia entre comillas y argumento sin mirar. En siete días, modifica la ficha intermedia con otro dato y justifica el cambio. En treinta días, plantea un caso nuevo sobre esta tarea y comprueba si puedes decidir sin consultar la solución. Ajusta los intervalos a tu disponibilidad.

**Autoevaluación:** marca «sin ayuda», «una pista», «varias pistas», «consulté solución» o «solo lectura»; repite si todavía no puedes explicar el resultado.
