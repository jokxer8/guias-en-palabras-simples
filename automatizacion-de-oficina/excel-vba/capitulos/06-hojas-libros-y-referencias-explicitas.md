# 06 · Hojas, libros y referencias explícitas

[← Capítulo 05](05-recorre-filas-y-detecta-la-ultima-fila.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 07](./07-tablas-filtros-y-validacion.md)

**Meta:** Leer un dato y su origen exacto aunque otra hoja o libro esté seleccionado.

## Antes de empezar: recupera y anticipa

Usa Excel de escritorio para Windows y una copia propia .xlsm sin información real. No habilites macros ajenas ni modifiques configuración de seguridad; Excel web no ejecuta VBA.

Sin consultar el capítulo anterior: Qué distingue dirección de celda y referencia de hoja? Por qué importa el libro? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Workbook representa archivo, Worksheet hoja; Set asigna objeto, ThisWorkbook señala libro de código, ActiveWorkbook puede cambiar; califica referencias de Cells/Range.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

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

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![ThisWorkbook: libro de la macro → Worksheets: hoja por nombre → Range: celda de origen explícito](../assets/mapa-06.svg)

</details>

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

<details>
<summary>Abre después de registrar tu predicción</summary>

Ejecuta F5 desde el editor, o selecciona la macro propia en el libro de prueba. Espera tres líneas: nombre de tu archivo, Recepcion: Entrada 10, Despacho: Salida 4. Selecciona Recepcion y repite; no debe cambiar el resultado. Si una hoja falta, la búsqueda por nombre produce error de ejecución 9; comprueba la pestaña y corrige el nombre en el código, no desactives los errores. Cierra otros archivos o usa exclusivamente copias ficticias; no se guardan cambios automáticamente.

</details>

### ¿Cuándo usarlo?

Cuando el resultado debe provenir de una hoja determinada, especialmente si trabajas con más de una. Usa ActiveWorkbook únicamente si la intención realmente es operar sobre el libro activo y con comprobaciones adecuadas.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Lee A1 de hoja Datos de libro propio. | Lee la dirección de la hoja explícitamente indicada en el libro propio. |
| Intermedio | Dos hojas Datos y Otra con A1 distinto; activa Otra y muestra siempre Datos. | El cambio de hoja activa no altera el dato recuperado de Datos. |
| Difícil | Dos copias ficticias con valores distintos; ejecuta macro de propia copia y confirma que no lee activa ajena ni cambia valores. | El origen se mantiene en ThisWorkbook aunque otra copia esté activa; ninguna copia se modifica. |

[Pistas progresivas](../practicas/06-pistas.md) · [Rectifica tus resultados](../practicas/06-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Workbook representa archivo, Worksheet hoja. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Práctica

En dos hojas nuevas, Ventas y Devoluciones, registra A2 como 12 y 3 respectivamente. Escribe una macro de solo lectura que muestre el nombre de cada hoja, sus números y el saldo 9. Selecciona una hoja distinta y verifica que el cálculo no cambia. Para convertir las dos celdas numéricas a Long utiliza CLng; no introduzcas texto ni decimales en este ejercicio.

- [Pistas](../practicas/06-pistas.md)
- [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

Fuentes: [Workbook](https://learn.microsoft.com/en-us/office/vba/api/excel.workbook) · [ThisWorkbook](https://learn.microsoft.com/en-us/office/vba/api/excel.application.thisworkbook) · [ActiveWorkbook](https://learn.microsoft.com/en-us/office/vba/api/excel.application.activeworkbook) · [Worksheet](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheet) · [Range](https://learn.microsoft.com/en-us/office/vba/api/excel.range%28object%29). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 05](05-recorre-filas-y-detecta-la-ultima-fila.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 07](./07-tablas-filtros-y-validacion.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Copia ficticia A hoja Datos A1=18; copia B A1=4. Predice qué devuelve la macro instalada en A al activar B.
- **7 días:** resuelve la recuperación de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2), indicando qué parte aplica a ThisWorkbook, Worksheet y referencias calificadas.
- **30 días:** completa la transferencia de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 07](07-tablas-filtros-y-validacion.md) cuando hayas terminado las prácticas.
