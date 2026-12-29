# 10 · Archivos, compresión y Using

[← Capítulo 09](09-genericos-y-linq.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 11 · Errores y depuración](11-errores-y-depuracion.md)

**Meta:** Escribir un archivo ficticio, empaquetarlo y leer su contenido dentro de un ZIP sin alterar el original.

## Antes de empezar

Una asociación necesita conservar una lista corta en un archivo comprimido para compartirla. Un ZIP agrupa archivos; no garantiza respaldo completo ni cifrado. Verificaremos que el contenido leído del paquete coincide con el que escribimos. La decisión importante es cerrar cada recurso antes de abrir el siguiente.

**Requisitos y preparación:** [01: entorno](01-crea-tu-primer-programa.md), [02: texto y tipos](02-guarda-datos-y-protege-sus-tipos.md), [07: procedimientos](07-funciones-byval-byref-y-recursion.md). Recupera el significado de String y de una variable local. En terminal de tu proyecto de consola crea manualmente una subcarpeta vacía llamada practica10 desde el explorador; usa una copia desechable, sin archivos previos y sin tocar otros directorios. Trabaja desde el directorio del proyecto, donde ejecutas dotnet run. No repitas sin preparar otra carpeta vacía o cambiar ambos nombres por otros inéditos. Si no tienes el entorno, realiza la traza en papel y conserva la ejecución como pendiente.

## Las piezas que vas a usar

- `Imports System.IO` permite usar Path, File y StreamReader; `Imports System.IO.Compression` permite ZipFile, ZipArchive y ZipArchiveMode. Son bibliotecas del SDK de .NET moderno, no requieren paquetes nuevos.
- Una ruta es la ubicación de un archivo. `Path.Combine("practica10", "turnos.txt")` une piezas con el separador apropiado; la coma separa argumentos. File.WriteAllText escribe texto y cierra internamente el archivo; sobrescribiría un archivo existente, por eso comprobamos File.Exists antes de escribir.
- `ZipFile.Open(paquete, ZipArchiveMode.Create)` abre un ZIP nuevo; `CreateEntryFromFile(origen, "turnos.txt")` copia el archivo en una entrada del ZIP, con ese nombre interno. No extraemos rutas de paquetes ajenos.
- `Using archivo As ZipArchive = ...` mantiene el recurso abierto únicamente dentro del bloque y lo libera al llegar a End Using, incluso si se produce una excepción recuperable. Cerrar el ZIP escribe su estructura final.
- `ZipFile.OpenRead(paquete)` abre después en modo lectura; GetEntry busca un nombre dentro. `Using lector As New StreamReader(entrada.Open())` abre el flujo de texto dentro de la entrada conocida; ReadToEnd lee el texto hasta el final. El lector se cierra primero y luego el ZIP. Los puntos encadenan la operación con el objeto; el paréntesis vacío indica que no se envían argumentos. El ejemplo crea la entrada y la lee sin modificarla; si falta, se detiene con error, que estudiaremos en 11.
- `If File.Exists(origen) OrElse File.Exists(paquete) Then ... Return` impide modificar trabajos previos. Return en Sub Main finaliza la rutina, sin valor de retorno.

## Del problema al ejemplo

**Predice primero:** El texto ficticio es TURNO-A. Predice si el paquete contendrá el nombre del archivo, su contenido o ambos, y si se conservará el archivo de origen. Qué debería pasar si vuelves a ejecutar la misma carpeta?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Archivo propio; Cerrar el ZIP; Leer y comparar](../assets/mapa-10.svg)

En Program.vb sustituye únicamente el código de práctica de tu proyecto; luego usa dotnet run.

~~~vb
Option Strict On
Option Explicit On
Option Infer On
Imports System.IO
Imports System.IO.Compression
Module Program
    Sub Main()
        Dim origen As String = Path.Combine("practica10", "turnos.txt")
        Dim paquete As String = Path.Combine("practica10", "turnos.zip")
        If File.Exists(origen) OrElse File.Exists(paquete) Then
            Console.WriteLine("Usa nombres nuevos")
            Return
        End If
        File.WriteAllText(origen, "TURNO-A")
        Using archivo As ZipArchive = ZipFile.Open(paquete, ZipArchiveMode.Create)
            archivo.CreateEntryFromFile(origen, "turnos.txt")
        End Using
        Using archivo As ZipArchive = ZipFile.OpenRead(paquete)
            Dim entrada As ZipArchiveEntry = archivo.GetEntry("turnos.txt")
            Using lector As New StreamReader(entrada.Open())
                Console.WriteLine(lector.ReadToEnd())
            End Using
        End Using
        Console.WriteLine(File.ReadAllText(origen))
    End Sub
End Module
~~~

Primero se comprueban ambos nombres; si alguno existe, se sale antes de escribir. Se espera TURNO-A dos veces, una lectura del paquete y otra del original. Comprueba en el explorador que existen ambos archivos. En otra carpeta vacía, cambia texto a TURNO-B y nombres de entrada en las dos operaciones coherentemente: debe leerse TURNO-B dos veces. Al repetir en la misma carpeta se espera «Usa nombres nuevos», sin tocar los archivos. Si una entrada no se encuentra, compara exactamente el nombre de creación y búsqueda; si no se puede abrir el ZIP, revisa que acabó End Using antes de abrir para lectura. No confundas un ZIP existente con uno que contiene el texto correcto.

</details>

## Cuándo utilizarlo

Para empaquetar datos propios de práctica y liberar recursos. No uses Create en archivos existentes, no abras ni extraigas paquetes desconocidos, no emplees el ZIP como cifrado.

## Tres retos independientes

Empieza cada caso en una copia de práctica nueva y anota la predicción antes de consultar pistas. Entrega el código propio, cada entrada, el resultado observado o razonado y una explicación de la regla utilizada. No uses datos privados. Si no tienes el entorno, no inventes una ejecución.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Carpeta nueva practica10a; archivo nota.txt con texto CAJA-4, paquete nota.zip. Lee del ZIP y del origen. | Guarda los dos nombres y textos leídos; justifica el orden de cierre. |
| Intermedia | En practica10b vacía, archivo aviso.txt y aviso.zip. Crea manualmente aviso.txt con el texto EXISTENTE; luego intenta ejecutar tu programa que escribiría NUEVO. En segunda carpeta practica10c vacía repite sin archivo previo. | Demuestra que el primer caso no escribe ZIP ni cambia texto; el segundo crea paquete y verifica NUEVO. |
| Difícil | Carpeta nueva practica10d; archivo sala.txt con NORTE, ZIP sala.zip. Un programa lee SUR o no encuentra entrada. Construye el flujo y luego reproduce de forma controlada una búsqueda de nombre distinto a sala.txt, únicamente en una copia nueva. | Entrega código y comparación del texto exacto; distingue error de nombre de contenido equivocado. Restaura el nombre y comprueba NORTE. |

[Pistas progresivas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Carpeta nueva t24, a.txt texto UNO, a.zip; crea y lee ambos.
- **7 días:** Carpeta nueva t7: existe b.zip vacío creado manualmente (solo para activar guarda), no b.txt; ejecuta la guarda.
- **30 días:** Carpeta nueva t30: texto DOS, entrada doc.txt, busca dato.txt; predice fallo y prepara reparación sin cambiar texto.

[Rectificación de los repasos, después de intentarlos](../practicas/10-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 no resuelvo aún; 1 consulté la solución; 2 necesité pistas; 3 sin ayuda; 4 explico y adapto. Registro por separado el entorno y la ayuda recibida. No es la nota acumulativa.

Este tramo 09–12 sigue abierto. El repaso individual se realiza desde este capítulo; la recuperación de módulo comienza después de su evaluación al completar el tramo. No se requiere resolver capítulos pendientes.

**Comprobación:** revisión documental y trazas de diseño de datos, no ejecución en SDK .NET para Visual Basic; pendiente de comprobación en ese entorno y de observación con estudiantes. Fuentes oficiales consultadas el 28/12/2026: [Using](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/using-statement) · [ZipArchive](https://learn.microsoft.com/en-us/dotnet/api/system.io.compression.ziparchive) · [ZipFileExtensions.CreateEntryFromFile](https://learn.microsoft.com/en-us/dotnet/api/system.io.compression.zipfileextensions.createentryfromfile).

[← Capítulo 09](09-genericos-y-linq.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 11 · Errores y depuración](11-errores-y-depuracion.md)
