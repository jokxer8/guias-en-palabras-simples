# PowerShell desde cero

![En palabras simples · PowerShell desde cero](assets/portada-en-palabras-simples.svg)

[← Sistemas operativos](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** En desarrollo · 13 capítulos publicados.

Automatiza trabajando con objetos.

## Antes de empezar

PowerShell moderno y una carpeta de prueba con archivos inventados. Las diferencias de Windows PowerShell 5.1 se indican cuando aplican.

## Empieza aquí

[Abre el primer capítulo](capitulos/01-reconoce-la-consola-y-sus-objetos.md).

**Último capítulo:** [13 · Práctica intermedia: identifica duplicados sin borrar](capitulos/13-practica-intermedia-identifica-duplicados.md).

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

Consulta los temas pendientes en el [Plan Maestro](PLAN-MAESTRO.md). El Plan Maestro pone los temas en orden y reserva las prácticas fácil, intermedia y avanzada para el final.

[Libro de referencia y secuencia](PLAN-MAESTRO.md) · [Referencia oficial del primer capítulo](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.management/get-childitem)
