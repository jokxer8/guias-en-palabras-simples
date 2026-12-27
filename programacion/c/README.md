# C desde cero

![En palabras simples · C desde cero](assets/portada-en-palabras-simples.svg)

[← Programación](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** Completa · 14 capítulos publicados.

De un programa pequeño a un inventario.

## Antes de empezar

Un editor y GCC. Los ejemplos se ejecutan en Bash, Linux o WSL.

## Empieza aquí

[Abre el primer capítulo](capitulos/01-compila-y-ejecuta-tu-primer-programa.md). Si ya recorriste la guía, ve a la [práctica final](capitulos/14-practicas-dificiles-construye-y-comprueba-un-inventario.md).

## Tu ruta de aprendizaje

![Compila un cálculo pequeño → Rechaza una cantidad inválida → Reabre el inventario candidato](assets/mapa-del-recorrido.svg)

1. Compila un cálculo pequeño.
2. Rechaza una cantidad inválida.
3. Reabre el inventario candidato.

**Meta del recorrido:** Validar movimientos, generar un archivo candidato y comprobar su contenido sin tocar el original.

## Una prueba para aterrizarlo

Un producto tiene 7 unidades. Aplica una salida de 3 y después intenta una salida de 8. La primera deja 4; la segunda debe rechazarse sin cambiar esas 4 unidades.

**Evidencia que puedes guardar al terminar:** Un registro de prueba que distinga operación válida, dato inválido y candidato guardado sin sobrescribir el original.

Escribe programas pequeños y aprende cómo C guarda y maneja los datos.

## Capítulos de la guía

1. [Compila y ejecuta tu primer programa en C](capitulos/01-compila-y-ejecuta-tu-primer-programa.md)
2. [Guarda números y muestra un total en C](capitulos/02-guarda-numeros-y-muestra-un-total.md)
3. [Toma decisiones con if y else](capitulos/03-toma-decisiones-con-if-y-else.md)
4. [Repite tareas con bucles y revisa sus límites](capitulos/04-repite-tareas-y-revisa-sus-limites.md)
5. [Divide el programa en funciones](capitulos/05-divide-el-programa-en-funciones.md)
6. [Guarda varios datos con arreglos y cadenas](capitulos/06-guarda-datos-con-arreglos-y-cadenas.md)
7. [Lee y valida texto sin superar el tamaño del búfer](capitulos/07-lee-y-valida-texto-con-fgets.md)
8. [Entiende direcciones, punteros y duración de los datos](capitulos/08-entiende-direcciones-punteros-y-duracion.md)
9. [Agrupa datos con estructuras y separa archivos](capitulos/09-agrupa-datos-y-separa-archivos.md)
10. [Maneja memoria dinámica sin perderla](capitulos/10-maneja-memoria-dinamica.md)
11. [Lee y escribe archivos, y comprueba errores](capitulos/11-lee-y-escribe-archivos-y-comprueba-errores.md)
12. [Prácticas fáciles: calcula, decide y repite](capitulos/12-practicas-faciles-calcula-decide-y-repite.md)
13. [Prácticas intermedias: valida y organiza registros](capitulos/13-practicas-intermedias-valida-y-organiza-registros.md)
14. [Prácticas difíciles: construye y comprueba un inventario](capitulos/14-practicas-dificiles-construye-y-comprueba-un-inventario.md)

Los ejemplos son propios. Para ampliar: [C Notes for Professionals (GoalKicker)](https://goalkicker.com/CBook/) y [Manual de GCC para C](https://gcc.gnu.org/onlinedocs/gcc/C-Dialect-Options.html).

[Evaluaciones acumulativas por módulo](EVALUACIONES-ACUMULATIVAS.md) · [Rectificación separada](practicas/evaluaciones-acumulativas-rectificacion.md)

## Recorrido y comprobación 3.1

Puedes empezar en papel prediciendo la salida; para demostrar ejecución necesitas editor, terminal y GCC autorizado. Si gcc --version no devuelve una versión, no instales nada por obligación: marca pendiente la compilación. El capítulo 01 explica cómo construir y comprobar el ejecutable. No es necesario conocer Bash; los comandos se explican allí.

[Matriz de conocimientos y dependencias](MATRIZ-CONOCIMIENTOS.md) · [Rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

| Tramo | Evaluación inicial | Para continuar |
|---|---|---|
| 01–05 · [cierre](capitulos/05-divide-el-programa-en-funciones.md) | [Módulo 1](EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [Siguiente tramo](capitulos/06-guarda-datos-con-arreglos-y-cadenas.md) si puedes explicar y resolver; si no, refuerza desde [el capítulo 01](capitulos/01-compila-y-ejecuta-tu-primer-programa.md). |
| 06–08 · [cierre](capitulos/08-entiende-direcciones-punteros-y-duracion.md) | [Módulo 2](EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [Siguiente tramo](capitulos/09-agrupa-datos-y-separa-archivos.md) si puedes explicar y resolver; si no, refuerza desde [el capítulo 06](capitulos/06-guarda-datos-con-arreglos-y-cadenas.md). |
| 09–11 · [cierre](capitulos/11-lee-y-escribe-archivos-y-comprueba-errores.md) | [Módulo 3](EVALUACIONES-ACUMULATIVAS.md#modulo-3) | [Siguiente tramo](capitulos/12-practicas-faciles-calcula-decide-y-repite.md) si puedes explicar y resolver; si no, refuerza desde [el capítulo 09](capitulos/09-agrupa-datos-y-separa-archivos.md). |

El recorrido no bloquea el acceso. Las evaluaciones comprueban el alcance publicado, no certifican nivel profesional ni resultados de estudiantes.

[Resultados de verificación 3.1](VALIDACION-3.1.md).
