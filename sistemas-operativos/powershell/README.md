# PowerShell desde cero

![En palabras simples · PowerShell desde cero](assets/portada-en-palabras-simples.svg)

[← Sistemas operativos](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** Ruta editorial completada · 14 capítulos publicados de 14.

Automatiza trabajando con objetos.

## Antes de empezar

PowerShell moderno y una carpeta de prueba con archivos inventados. Las diferencias de Windows PowerShell 5.1 se indican cuando aplican.

## Empieza aquí

[Abre el primer capítulo](capitulos/01-reconoce-la-consola-y-sus-objetos.md).

**Último capítulo:** [14 · Práctica avanzada: comando de revisión con WhatIf, Pester y salida auditable](capitulos/14-practica-avanzada-comando-de-revision-auditable.md).

## Tu ruta de aprendizaje

![Selecciona propiedades de archivos → Filtra y exporta un informe → Prueba antes de aplicar cambios](assets/mapa-del-recorrido.svg)

1. Selecciona propiedades de archivos.
2. Filtra y exporta un informe.
3. Prueba antes de aplicar cambios.

**Meta del recorrido:** Construir un informe por propiedades y verificar una automatización antes de aplicar cambios.

## Una prueba para aterrizarlo

Revisa dos archivos de prueba: uno vacío y otro con datos. El vacío debe mostrar `Length = 0`. Quitar la columna `Length` de la salida no cambia el archivo: solo cambia qué propiedad ves.

**Evidencia que puedes guardar al terminar:** Un inventario que usa objetos con nombre y tamaño, y una automatización con salida comprobable antes de modificar nada.

## Qué comprobarás en el primer capítulo

**Resultado esperado:** Verás versión y edición, y una fila por archivo. Length indica bytes, no caracteres ni el espacio asignado en disco.

**Práctica:** Añade un archivo de prueba vacío y ejecuta solo la segunda orden. Después cambia Select-Object para mostrar únicamente Name.

[Pistas](practicas/01-pistas.md) · [Rectifica tu solución](practicas/01-rectifica-tu-solucion.md)

## Qué viene después

La ruta editorial tiene todos sus capítulos publicados. Completa las prácticas fácil, intermedia y avanzada, y consulta las comprobaciones pendientes en el [Plan Maestro](PLAN-MAESTRO.md). Publicación no equivale a ejecución de todos los ejemplos.

[Libro de referencia y secuencia](PLAN-MAESTRO.md) · [Referencia oficial del primer capítulo](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.management/get-childitem)


## Recorrido acumulativo 3.1

[Preparación inicial: lectura o laboratorio](PREPARA-TU-ENTORNO.md)

Consulta la [matriz de conocimientos](MATRIZ-DE-CONOCIMIENTOS.csv) para identificar conceptos centrales, requisitos y evaluación prevista.

- Capítulos 01–05 → [evaluación del módulo 1](evaluaciones/EVALUACIONES.md#modulo-1) → [recuperación](evaluaciones/EVALUACIONES.md#recuperacion-1).
- Capítulos 06–11 → [evaluación del módulo 2](evaluaciones/EVALUACIONES.md#modulo-2) → [recuperación](evaluaciones/EVALUACIONES.md#recuperacion-2).
- Capítulos 12–14 → [evaluación del módulo 3](evaluaciones/EVALUACIONES.md#modulo-3) → [recuperación](evaluaciones/EVALUACIONES.md#recuperacion-3).

Las pruebas se registran con entorno y resultados; si faltan herramientas, conserva la predicción documental y marca la ejecución pendiente.
