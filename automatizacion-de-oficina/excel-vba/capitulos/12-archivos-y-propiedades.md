# 12 · Archivos y propiedades

[← Capítulo 11](11-resumenes-tablas-dinamicas-y-graficos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 13 →](13-automatizacion-entre-aplicaciones-y-binding.md)

**Meta:** Identificar el propio libro, comprobar la existencia de un archivo local y distinguir propiedad, ausencia y tamaño cero.

## Antes de empezar

Una persona prepara una entrega y debe saber qué copia del libro usa y si hay un fichero de evidencia adjunto. El nombre del libro no distingue carpetas; la ruta sí. Un archivo de cero bytes existe, pero no contiene datos. Una propiedad del libro describe el documento, no su contenido.

**Requisitos y preparación:** [06: ThisWorkbook](06-hojas-libros-y-referencias-explicitas.md), [10: procedimientos](10-funciones-propias-y-controles.md). En carpeta local nueva y vacía guarda una copia .xlsm propia como Ensayo.xlsm. En la misma carpeta crea desde editor de texto dos archivos: vacío.txt sin contenido (comprueba 0 bytes en propiedades del explorador), nota.txt con texto ASCII ABC sin salto final (3 bytes). No uses rutas de red, sincronizadas ni archivos externos. No crees falta.txt.

## Las piezas que vas a usar

- ThisWorkbook identifica el libro que contiene el código; Name devuelve nombre, Path carpeta, FullName nombre con ruta. Si Path = "" el libro no se ha guardado localmente. No es equivalente a ActiveWorkbook.
- Application.PathSeparator da el separador de la plataforma; & concatena texto. Se construye la ruta usando la carpeta explícita.
- Dir(ruta) devuelve nombre si existe un archivo ordinario con ese nombre, o cadena vacía si no encuentra coincidencia. No uses comodines aquí. FileLen(ruta) devuelve bytes del archivo cerrado; llama solo después de encontrarlo. La carpeta se mantiene sin cambios durante este ensayo.
- BuiltinDocumentProperties es colección de metadatos del libro; una propiedad puede carecer de valor. Como panorama, Name/Path/FullName son propiedades de identidad, distintas de Autor/Título/Fecha. No leas metadatos privados ni asumas que se definieron. La lectura generalizada de propiedades y errores se profundiza después.
- MsgBox muestra texto; Exit Sub termina sin seguir leyendo cuando no corresponde. No abras, muevas ni borres archivos.

## Del problema al ejemplo

**Predice primero:** Qué mostraría la macro para vacío.txt, nota.txt y falta.txt? Es posible que dos tengan cero bytes pero no signifiquen lo mismo?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Identificar el libro → Comprobar existencia → Medir si existe](../assets/mapa-12.svg)

Pega en módulo estándar del libro Ensayo.xlsm. Ejecuta con el archivo de prueba; cambia el literal nota.txt para los demás casos.

~~~vb
Option Explicit
Sub RevisarEntrega()
    Dim ruta As String
    If ThisWorkbook.Path = "" Then
        MsgBox "Guarda primero tu copia local"
        Exit Sub
    End If
    MsgBox ThisWorkbook.FullName
    ruta = ThisWorkbook.Path & Application.PathSeparator & "nota.txt"
    If Dir(ruta) = "" Then
        MsgBox "No encontrado"
        Exit Sub
    End If
    MsgBox "Bytes: " & FileLen(ruta)
End Sub
~~~
El procedimiento usa información del libro y del fichero; no abre el contenido ni modifica los archivos.

La ruta completa identifica el libro. nota.txt da Bytes: 3; vacío.txt da Bytes: 0; falta.txt da No encontrado y no intenta FileLen. Si la copia no está guardada, se detiene antes de construir ruta. Si se muestra otro libro, revisa si usaste ActiveWorkbook; incluso si coinciden cuando tu libro está activo, abre otra copia ficticia y compara la referencia. Si falla FileLen, comprueba que archivo no se movió entre las dos operaciones; no ocultes el error.

</details>

## Cuándo utilizarlo

Para inventarios de archivos propios y comprobaciones previas a entregas. La existencia no demuestra contenido correcto ni respaldo. No ejecutes macros desconocidas ni inspecciones carpetas ajenas.

## Tres retos independientes

Resuelve con casos ficticios en una copia propia nueva. Anota predicción, procedimiento, resultado observado o razonado, pruebas y explicación de tu decisión. No consultes las claves antes de intentar, ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Copia local propia; archivo a.txt con ASCII HOLA sin salto (4 bytes), b.txt vacío, c.txt ausente. | Informa ruta completa y estado de cada archivo; no modifica datos. |
| Intermedia | Dos carpetas locales de ensayo A y B; A contiene Informe.xlsm y B contiene InformeB.xlsm; A contiene prueba.txt con ASCII UNO sin salto (3 bytes), B no tiene prueba.txt. Ejecuta macro del libro A incluso si B está activa. | Identifica A y muestra tamaño; explica diferencia con ActiveWorkbook; no cambia B. |
| Difícil | Libro local C y archivo cero.txt vacío; falta.txt no existe; un informe dice que ambos tienen tamaño cero. Revisa además datos.txt con ASCII XYZQ sin salto (4 bytes). | Separa ausencia de cero, identifica error y muestra estados correctos sin alterar archivos. |

[Pistas progresivas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Carpeta con u.txt (ASCII AB sin salto, 2 bytes) y v.txt ausente.
- **7 días:** Dos libros distintos con mismo nombre en carpetas separadas, abiertos uno a la vez; solo el primero tiene nota.txt de 0 bytes. Predice resultado de la macro.
- **30 días:** Copia sin guardar y archivo dado; explica por qué no se debe deducir ruta de la ventana. Guarda copia en carpeta nueva y prepara archivo con ASCII Q (1 byte).

[Rectificación de los repasos, después de intentarlos](../practicas/12-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra el entorno y ayuda por separado.

**Cierre del módulo 3 (09–12).** Intenta la [evaluación acumulativa](../evaluaciones/EVALUACIONES.md#modulo-3) antes de avanzar, con la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Elige primero un plan y registra autonomía; consulta las pistas solo tras intentar y rectifica si es necesario. El 80/100 es orientativo y requiere cumplir funcionamiento y seguridad esenciales. Si no puedes explicar una decisión, vuelve al [capítulo 09](09-formato-condicional-y-rangos-combinados.md). La recuperación acumulativa empieza al terminar el módulo; continúa con el [capítulo 13](13-automatizacion-entre-aplicaciones-y-binding.md).

**Comprobación:** revisión documental y contrapruebas de diseño, no ejecución en Excel de escritorio con VBA. Sin observación con estudiantes. Fuentes oficiales consultadas el 29/12/2026: [FullName](https://learn.microsoft.com/en-us/office/vba/api/excel.workbook.fullname) · [Dir](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/dir-function) · [FileLen](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/filelen-function) · [BuiltinDocumentProperties](https://learn.microsoft.com/en-us/office/vba/api/excel.workbook.builtindocumentproperties).

[← Capítulo 11](11-resumenes-tablas-dinamicas-y-graficos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 13 →](13-automatizacion-entre-aplicaciones-y-binding.md)
