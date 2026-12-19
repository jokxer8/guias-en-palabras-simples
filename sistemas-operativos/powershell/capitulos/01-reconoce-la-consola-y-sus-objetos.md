# 01 · Reconoce la consola y sus objetos

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

Quieres conocer los nombres y tamaños de dos archivos de una carpeta de prueba. En PowerShell cada archivo se representa como un objeto: un elemento con propiedades como `Name` y `Length`. `Get-ChildItem` pide los archivos, `-LiteralPath .` indica la carpeta actual y `-File` pide solo archivos. `|` pasa los resultados, `Sort-Object` los ordena y `Select-Object` elige las propiedades visibles. Ninguna instrucción modifica archivos.

## ¿Por qué?

Quieres revisar nombres y tamaños sin tener que recortar una salida de texto a mano.

## ¿Para qué?

Reconocer la versión y pedir propiedades concretas de archivos de prueba.

## ¿Cómo?

![Archivos → objetos FileInfo → Nombre y tamaño](../assets/01-recorrido.svg)

Abre PowerShell en una carpeta de prueba que tenga dos archivos de ejemplo. `pwsh` es PowerShell moderno y funciona en Windows, macOS y Linux; Windows PowerShell 5.1 es distinto. El ejemplo solo lee el directorio actual.

**Antes de probarlo:** El primer comando consulta la versión. Para el segundo, imagina tres pasos: listar, ordenar y elegir qué ver. Predice qué pasaría si escogieras solo Name.

```powershell
$PSVersionTable | Select-Object PSVersion, PSEdition
Get-ChildItem -LiteralPath . -File |
    Sort-Object Name |
    Select-Object Name, Length
```

**Resultado esperado:** Verás versión y edición, y una fila por archivo. Length indica bytes, no caracteres ni el espacio asignado en disco.

## ¿Cuándo usarlo?

Para inventariar archivos y aprovechar propiedades en el siguiente comando. No asumas que un programa nativo devuelve objetos igual que un cmdlet.

### Practica y comprueba

Añade un archivo de prueba vacío y ejecuta solo la segunda orden. Después cambia Select-Object para mostrar únicamente Name.

Predice el tamaño de un archivo vacío antes de mirar la tabla y explica por qué dejar de mostrar Length no cambia el archivo.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** Revisión documental con la referencia oficial. Ejecución en el motor o consola correspondiente pendiente.

[Referencia oficial](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.management/get-childitem) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente:** [02 · Guarda datos en variables tipadas](02-guarda-datos-en-variables-tipadas.md).
