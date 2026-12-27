# 01 · Reconoce la consola y sus objetos

[Preparación inicial: lectura o laboratorio](../PREPARA-TU-ENTORNO.md)

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: observa y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Antes de conocer la herramienta, piensa en una situación cotidiana: Un archivo tiene propiedades; seleccionar qué mostrar no lo modifica. No necesitas recordar ninguna lección técnica previa. Escribe qué sabes y qué preguntas tienes.

**Piezas que necesitas reconocer.** $ introduce variable, el punto representa carpeta actual, -LiteralPath no interpreta comodines, coma separa propiedades; la barra vertical entrega objetos al siguiente cmdlet.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## De qué trata este capítulo

Quieres conocer los nombres y tamaños de dos archivos de una carpeta de prueba. En PowerShell cada archivo se representa como un objeto: un elemento con propiedades como `Name` y `Length`. `Get-ChildItem` pide los archivos, `-LiteralPath .` indica la carpeta actual y `-File` pide solo archivos. `|` pasa los resultados, `Sort-Object` los ordena y `Select-Object` elige las propiedades visibles. Ninguna instrucción modifica archivos.

## ¿Por qué?

Quieres revisar nombres y tamaños sin tener que recortar una salida de texto a mano.

## ¿Para qué?

Reconocer la versión y pedir propiedades concretas de archivos de prueba.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Archivos → objetos FileInfo → Nombre y tamaño](../assets/01-recorrido.svg)

</details>

Abre PowerShell en una carpeta de prueba que tenga únicamente los dos primeros [archivos preparados](../practicas/datos/01/README.md): vacio.txt (vacío) y nota.txt (AB). Copia los originales siguiendo la preparación para no agregar saltos de línea ni bytes de codificación. `pwsh` es PowerShell moderno y funciona en Windows, macOS y Linux; Windows PowerShell 5.1 es distinto. El ejemplo solo lee el directorio actual.

**Antes de probarlo:** El primer comando consulta la versión. Para el segundo, imagina tres pasos: listar, ordenar y elegir qué ver. Predice qué pasaría si escogieras solo Name.

```powershell
$PSVersionTable | Select-Object PSVersion, PSEdition
Get-ChildItem -LiteralPath . -File |
    Sort-Object Name |
    Select-Object Name, Length
```

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** Verás versión y edición, y una fila por archivo. Length indica bytes, no caracteres ni el espacio asignado en disco.

</details>

## ¿Cuándo usarlo?

Para inventariar archivos y aprovechar propiedades en el siguiente comando. No asumas que un programa nativo devuelve objetos igual que un cmdlet.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Con los archivos preparados vacio.txt y nota.txt en carpeta nueva, lista nombre y bytes. | Lista exactamente ambos nombres y tamaños en bytes, sin modificar archivos. |
| Intermedio | Agrega el archivo preparado z.txt de tres bytes, ordena y muestra solo nombre; compara antes y después. | La proyección omite Length de la salida, ordena nombres y conserva los tres archivos. |
| Difícil | En otra carpeta nueva copia los tres archivos preparados; lista propiedades y versión; explica qué no se puede concluir del tamaño sobre el contenido y no cambies archivos. | Registra la versión y tamaño de cada elemento; distingue tamaño de contenido sin tocar el origen. |

[Pistas progresivas](../practicas/01-pistas.md) · [Rectifica tus resultados](../practicas/01-rectifica-tu-solucion.md)

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. $ introduce variable, el punto representa carpeta actual, -LiteralPath no interpreta comodines, coma separa propiedades. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Añade un archivo de prueba vacío y ejecuta solo la segunda orden. Después cambia Select-Object para mostrar únicamente Name.

Predice el tamaño de un archivo vacío antes de mirar la tabla y explica por qué dejar de mostrar Length no cambia el archivo.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** Revisión documental con la referencia oficial. Ejecución en el motor o consola correspondiente pendiente.

[Referencia oficial](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.management/get-childitem) · [Ver qué sigue](../PLAN-MAESTRO.md)



## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** En papel, usa dos nuevas fichas: a.txt vacío y b.txt con texto ABCD (4 bytes ASCII, sin salto). Predice Name y Length; luego anticipa la salida con solo Name. Si quieres repetir en laboratorio, conserva solo los archivos de prueba y verifica sus tamaños; si no coinciden, declara la diferencia. Explica por qué una selección de propiedades no cambia los archivos.
- **7 días:** Fichas ficticias A.txt=ABC (3 bytes) y B.txt=vacío. Dibuja los objetos con Name/Length; selecciona solo Name y explica qué datos dejan de verse sin cambiar archivos.
- **30 días:** Una tabla solo muestra nombres y alguien afirma que los tamaños desaparecieron. Comprueba la diferencia entre seleccionar propiedades y modificar el archivo; usa los tamaños originales como control.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-01).
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 02](02-guarda-datos-en-variables-tipadas.md) cuando hayas terminado las prácticas.
