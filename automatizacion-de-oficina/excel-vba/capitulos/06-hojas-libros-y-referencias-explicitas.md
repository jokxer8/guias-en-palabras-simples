# 06 · Hojas, libros y referencias explícitas

[← Capítulo 05](05-recorre-filas-y-detecta-la-ultima-fila.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Tablas, filtros y validación

**Meta:** Leer un dato y su origen exacto aunque otra hoja o libro esté seleccionado.

## Antes de escribir

Un libro tiene una hoja de recepción y otra de despacho. En ambas hay un dato en A2, pero representan tareas diferentes. Si la macro toma la hoja visible en vez de la hoja que corresponde, el resultado puede parecer correcto mientras lee el dato equivocado. Vamos a nombrar el origen de cada lectura.

### Las piezas que vas a usar

- `Workbook` es un libro completo (archivo de Excel). `Worksheet` representa una hoja dentro del libro. `Dim libro As Workbook` y `Dim origen As Worksheet` declaran referencias; Set las asigna.
- `ThisWorkbook` se refiere al libro que contiene el código; `ActiveWorkbook` al que el usuario tiene activo. No son necesariamente el mismo. `ActiveSheet` devuelve la hoja activa y puede ser otro tipo de hoja, no siempre Worksheet.
- `libro.Worksheets("Recepcion")` pide una hoja por su nombre dentro de ese libro: el punto relaciona objeto y colección, las comillas contienen el nombre exacto y paréntesis entregan ese argumento. `Workbooks("Otro.xlsx")` buscaría otro libro ya abierto; no lo necesitamos y no debemos abrir archivos ajenos.
- `.Name` devuelve el nombre del libro o hoja. `origen.Range("A2").Value` lee el contenido de A2 de esa hoja. & une varias partes de texto; CStr convierte a texto. `CLng(valor)` convierte un valor numérico a un entero Long; en la práctica solo usaremos números enteros. `vbCrLf` es una constante de VBA que inserta un salto de línea en la cadena del mensaje.

### ¿Por qué?

Depender de lo que está seleccionado puede cambiar el resultado de una misma macro.

### ¿Para qué?

Para distinguir origen y destino de las futuras tablas o informes, sin activar hojas ni modificar datos.

![ThisWorkbook: libro de la macro → Worksheets: hoja por nombre → Range: celda de origen explícito](../assets/mapa-06.svg)

### ¿Cómo?

Usa LaboratorioVBA.xlsm, copia de prueba. Crea Recepcion y Despacho; en A2 escribe respectivamente Entrada 10 y Salida 4. Agrega el Sub a un módulo estándar, conservando Option Explicit una sola vez. Selecciona Despacho antes de ejecutar. El código lee ambos orígenes por nombre y muestra qué hoja corresponde a cada valor. No usa Select ni Activate, por lo que no cambia la pestaña visible.

~~~vb
Option Explicit

Sub IdentificarOrigen()
    Dim libro As Workbook
    Dim origen As Worksheet
    Dim destino As Worksheet

    Set libro = ThisWorkbook
    Set origen = libro.Worksheets("Recepcion")
    Set destino = libro.Worksheets("Despacho")

    MsgBox libro.Name & vbCrLf & origen.Name & ": " & CStr(origen.Range("A2").Value) & vbCrLf & destino.Name & ": " & CStr(destino.Range("A2").Value)
End Sub
~~~

Ejecuta F5 desde el editor, o selecciona la macro propia en el libro de prueba. Espera tres líneas: nombre de tu archivo, Recepcion: Entrada 10, Despacho: Salida 4. Selecciona Recepcion y repite; no debe cambiar el resultado. Si una hoja falta, la búsqueda por nombre produce error de ejecución 9; comprueba la pestaña y corrige el nombre en el código, no desactives los errores. Cierra otros archivos o usa exclusivamente copias ficticias; no se guardan cambios automáticamente.

### ¿Cuándo usarlo?

Cuando el resultado debe provenir de una hoja determinada, especialmente si trabajas con más de una. Usa ActiveWorkbook únicamente si la intención realmente es operar sobre el libro activo y con comprobaciones adecuadas.

### Práctica

En dos hojas nuevas, Ventas y Devoluciones, registra A2 como 12 y 3 respectivamente. Escribe una macro de solo lectura que muestre el nombre de cada hoja, sus números y el saldo 9. Selecciona una hoja distinta y verifica que el cálculo no cambia. Para convertir las dos celdas numéricas a Long utiliza CLng; no introduzcas texto ni decimales en este ejercicio.

- [Pistas](../practicas/06-pistas.md)
- [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

Fuentes: [Workbook](https://learn.microsoft.com/en-us/office/vba/api/excel.workbook) · [ThisWorkbook](https://learn.microsoft.com/en-us/office/vba/api/excel.application.thisworkbook) · [ActiveWorkbook](https://learn.microsoft.com/en-us/office/vba/api/excel.application.activeworkbook) · [Worksheet](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheet) · [Range](https://learn.microsoft.com/en-us/office/vba/api/excel.range%28object%29). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 05](05-recorre-filas-y-detecta-la-ultima-fila.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Tablas, filtros y validación
