# 13 · Automatización entre aplicaciones y binding

[← Capítulo 12](12-archivos-y-propiedades.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 14 →](14-sql-local-depuracion-y-seguridad.md)

**Meta:** Distinguir referencias tempranas y tardías y controlar un documento propio temporal.

## Antes de empezar

Una hoja contiene información y deseas preparar una nota en Word sin volver a teclearla. Excel y Word son aplicaciones distintas: un objeto representa una aplicación, documento u otro recurso que puedes controlar. Binding (enlace) indica cuándo VBA conoce los tipos de ese objeto y puede resolver sus miembros.

**Preparación:** retoma [06](06-hojas-libros-y-referencias-explicitas.md) y [12](12-archivos-y-propiedades.md). Para la práctica opcional usa Excel y Word de escritorio en Windows ya instalados y autorizados, copia local .xlsm y documento temporal sin datos privados. No uses documentos existentes ni GetObject. Si Word no está disponible, realiza el trazado en papel.

## Las piezas que vas a usar

- Dim app As Object declara una referencia de tipo general: enlace tardío, los miembros se resuelven al ejecutar. En enlace temprano, Word.Application sería un tipo de la biblioteca de objetos de Word referenciada en el editor; facilita autocompletado y comprobación de miembros. No agregues referencias en equipos sin autorización.
- Set asigna una referencia de objeto, no texto; CreateObject("Word.Application") solicita una nueva instancia de automatización. No uses GetObject, que puede conectarse a una aplicación abierta. El punto accede a una propiedad o método.
- Documents.Add crea un documento nuevo en esa instancia; Content.Text reemplaza texto en ese documento, no en la hoja. Visible = True muestra la aplicación. MsgBox espera confirmación para revisar el resultado.
- Close 0 cierra sin guardar cambios (wdDoNotSaveChanges), Quit 0 termina la instancia propia sin guardar. Al usar enlace tardío, explicitar ese valor evita depender de una constante Word no referenciada. Set ... = Nothing suelta la referencia. Cerrar documento y finalizar aplicación son operaciones distintas.
- Para el camino de fallo, On Error GoTo Fallo indica a dónde saltar ante error de ejecución; GoTo Salida salta a limpieza normal, Exit Sub evita ejecutar otras instrucciones. Los nombres seguidos de : son etiquetas. On Error Resume Next solo en limpieza intenta avanzar si falla una liberación; On Error GoTo 0 restaura manejo normal. Is Nothing comprueba si hay objeto; Not invierte. Err.Description informa el error antes de limpiar.

## Del problema al ejemplo

**Predice primero:** La nota temporal contiene "Revisión: 3". Qué objeto contiene el texto y cuál permite cerrar el programa? Qué sucede si Word no está instalado?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Excel: dato → Instancia Word propia → Nota y limpieza](../assets/mapa-13.svg)

~~~vb
Option Explicit
Sub CrearNotaTemporal()
    Dim app As Object
    Dim doc As Object
    Dim texto As String
    texto = "Revisión: 3"
    On Error GoTo Fallo
    Set app = CreateObject("Word.Application")
    Set doc = app.Documents.Add
    doc.Content.Text = texto
    app.Visible = True
    MsgBox "Revise la nota temporal y pulse Aceptar."
    GoTo Salida
Fallo:
    MsgBox "No se completó: " & Err.Description
Salida:
    On Error Resume Next
    If Not doc Is Nothing Then doc.Close 0
    If Not app Is Nothing Then app.Quit 0
    Set doc = Nothing
    Set app = Nothing
    On Error GoTo 0
End Sub
~~~

La nota aparece en un documento nuevo. Tras aceptar, se cierra sin guardar y se termina la instancia creada. No se genera archivo ni se modifica el libro. Si la creación falla, se muestra el error y no se intenta cerrar una referencia inexistente. El código no aporta evidencia de Office por sí solo; comprueba el documento visualmente si tienes entorno. El enlace temprano requeriría cambiar declaraciones de tipo y referencia autorizada; escribir As Word.Application sin referencia puede impedir compilar. Nunca cierres una instancia ajena.

</details>

## Cuándo utilizarlo

Para transferir información a una aplicación distinta con su interfaz de objetos disponible. La automatización local no necesita enviar datos a internet; una aplicación ausente o una referencia incorrecta debe registrarse como pendiente.

## Tres retos independientes

Resuelve con datos ficticios. Anota predicción, procedimiento, resultado observado o razonado, pruebas y explicación. No consultes las claves antes de intentar ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Nota ficticia "Entrega: 7". | Traza creación, texto y cierre sin archivo. |
| Intermedia | Compara en papel enlace temprano y tardío para "Lista: 4". | Explica dependencia, tipo y detección de miembro mal escrito; conserva comportamiento. |
| Difícil | Fallo al crear documento tras crear instancia. Existe otro Word con documento personal abierto. | Diseña limpieza solo sobre la instancia propia; no cierres el documento personal. |

[Pistas progresivas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Traza una nota "A: 0".
- **7 días:** Compara falta de biblioteca con falta de aplicación.
- **30 días:** Explica por qué GetObject seguido de Quit podría afectar otra sesión.

[Rectificación de los repasos, después de intentarlos](../practicas/13-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra el entorno y ayuda por separado.

**Comprobación:** revisión documental y contrapruebas de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes oficiales consultadas el 30/12/2026: [CreateObject](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/createobject-function) · [On Error](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/on-error-statement).

[← Capítulo 12](12-archivos-y-propiedades.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 14 →](14-sql-local-depuracion-y-seguridad.md)
