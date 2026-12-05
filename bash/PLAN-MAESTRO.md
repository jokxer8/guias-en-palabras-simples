# Plan Maestro · Bash desde cero

[← Guía](README.md) · [Capítulos](capitulos/README.md)

| Tramo | Qué aprenderás | Cómo lo compruebas |
|---|---|---|
| 01–02 · Primeras órdenes | Terminal, Bash, comandos, argumentos y comillas. | Explicas qué leyó Bash y por qué una frase con espacios se mantiene unida. |
| 03–04 · Manejo de datos | Variables, entrada, salida y tuberías. | Pasas datos inventados entre comandos sin sobrescribir archivos. |
| 05–06 · Primer guion | Códigos de salida y condiciones. | Ejecutas dos casos y explicas por qué dan resultados distintos. |
| 07–10 · Automatiza una tarea | Bucles, funciones, validación y proyecto final. | Generas un informe repetible sin tocar datos reales. |

Cada tema responde **¿Por qué?**, **¿Para qué?**, **¿Cómo?** y **¿Cuándo usarlo?**. Trabaja en una carpeta de práctica, comprueba el resultado y marca como «solo lectura» lo que no ejecutaste.

## Recorrido capítulo a capítulo

La tabla combina capítulos disponibles y próximos capítulos en el orden de aprendizaje. **Pendiente** significa planificado, sin archivo ni fecha comprometida; **Publicado** significa que el capítulo está accesible, no que el lector ya hizo la práctica.

| Capítulo | Aprende antes | Qué puedes comprobar | Estado |
|---|---|---|---|
| [01 · Qué es Bash y tu primer comando](capitulos/01-que-es-bash.md) | Ninguno | Distingues terminal e intérprete y muestras una frase. | Publicado |
| [02 · Mantén juntas las palabras con comillas](capitulos/02-argumentos-y-comillas.md) | 01 | Compruebas cuándo una frase llega como uno o varios argumentos. | Publicado |
| [03 · Guarda un valor y úsalo con comillas](capitulos/03-guarda-un-valor-en-una-variable.md) | 02 | Reutilizas una frase y conservas sus espacios. | Publicado |
| [04 · Conecta entrada y salida con tuberías](capitulos/04-conecta-comandos-con-tuberias.md) | 03 | Seleccionas y cuentas líneas sin escribir un archivo. | Publicado |
| 05 · Lee el resultado de un comando con su código de salida | 04 | Distingues salida visible de éxito o fallo con dos casos de prueba. | Pendiente |
| 06 · Escribe tu primer guion con una decisión | 03 y 05 | Tu script toma dos caminos con datos inventados y explica el resultado de cada uno. | Pendiente |
| 07 · Recorre una lista sin romper nombres con espacios | 02, 03 y 06 | Procesas cada elemento exactamente una vez, incluido el que contiene espacios. | Pendiente |
| 08 · Reutiliza una comprobación con funciones | 06 y 07 | Llamas a una función con dos entradas distintas y compruebas que no duplica lógica. | Pendiente |
| 09 · Valida argumentos y evita sobrescribir datos | 05 y 08 | Compruebas la entrada válida, la ausencia de argumentos y una ruta que no se debe modificar. | Pendiente |
| 10 · Proyecto: genera un informe repetible de archivos de prueba | 07–09 | Dos ejecuciones sobre datos iguales producen un resultado coherente y no alteran los originales. | Pendiente |

**Fuentes:** [manual oficial de GNU Bash](https://www.gnu.org/software/bash/manual/bash.html) y, como apoyo complementario, [Bash Notes for Professionals](https://goalkicker.com/BashBook/) (GoalKicker y colaboradores de Stack Overflow Documentation).
