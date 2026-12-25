# 03 · Celdas, rangos y nombres

[← Capítulo 02](02-variables-y-funciones-sencillas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 04](04-decisiones-y-arreglos.md)

**Meta:** Leer dos celdas de una hoja propia, acceder por posición o dirección y reconocer un rango con nombre.

## Antes de escribir

En casa llevas una lista de cajas de archivadores. En Excel tienes una cantidad en A1 y otra en A2. Hasta ahora habíamos guardado los datos directamente en VBA. Hoy aprenderás a leer esos valores desde la hoja, sin modificarlos. Así podrás cambiar las cifras en Excel sin volver a redactar la macro.

### Las piezas que vas a usar

- Una hoja organiza datos en filas (números) y columnas (letras). `A1` es columna A, fila 1; `A1:A2` es el rango continuo desde A1 hasta A2, con el signo dos puntos separando sus extremos.
- `ThisWorkbook` es el libro que contiene esta macro, no necesariamente el libro activo. `Worksheets("Prueba")` selecciona por nombre una hoja de ese libro. Escribe el nombre exacto entre comillas.
- Un objeto representa algo que Excel puede manejar: un libro, una hoja o una celda. `Dim hoja As Worksheet` declara una variable que puede apuntar a una hoja. Como es un objeto, `Set hoja = ThisWorkbook.Worksheets("Prueba")` establece esa referencia. Los valores numéricos y de texto se asignan con = sin Set.
- `hoja.Range("A1")` selecciona la celda A1; `hoja.Cells(2, 1)` selecciona fila 2, columna 1. La coma separa dos argumentos, en orden fila y columna. El punto accede a una propiedad del objeto; `.Value` lee el valor de una celda. No escribe nada si se encuentra en el lado derecho de una asignación.
- Un nombre de rango es una etiqueta para una celda o conjunto de celdas. Crearemos `PrimeraCaja` para A1. `hoja.Range("PrimeraCaja").Value` lee el mismo dato aunque lo llamemos por su nombre.
- `Dim primera As Long` declara un entero; `CLng(valor)` convierte el dato a un entero Long, y redondea fracciones. Usaremos solo enteros pequeños conocidos para que no haya pérdida. En un capítulo posterior validaremos datos de otro origen. `+` suma, `&` concatena textos y `CStr` convierte a texto para el mensaje, como aprendiste en 02.

### ¿Por qué?

Una macro debe saber de qué hoja toma los datos. Depender de la selección activa puede producir resultados diferentes al cambiar de pestaña.

### ¿Para qué?

Para consultar datos de una hoja concreta y usar sus valores en un cálculo.

![Hoja Prueba → A1 y A2 → rango con nombre → leer sin escribir](../assets/mapa-03.svg)

### ¿Cómo?

Abre tu copia LaboratorioVBA.xlsm. Agrega una hoja de práctica propia, nómbrala Prueba y coloca los enteros 7 en A1 y 5 en A2. Selecciona A1. En el cuadro de nombres (junto a la barra de fórmulas, donde suele verse A1), escribe PrimeraCaja y pulsa Enter. Si ya existe un nombre PrimeraCaja, comprueba que se refiere a esta celda; usa una copia nueva si pertenece a otro rango. El nombre no lleva espacios.

En el editor VBA conserva Option Explicit y los Sub previos. Agrega este procedimiento fuera de los anteriores. El ejemplo completo contiene Option Explicit una vez; no dupliques esa línea. Primero navega hacia la hoja correcta; luego lee por dirección y posición; finalmente compara la lectura por nombre y presenta la suma.

~~~vb
Option Explicit

Sub LeerCajas()
    Dim hoja As Worksheet
    Dim primera As Long
    Dim segunda As Long
    Dim porNombre As Long

    Set hoja = ThisWorkbook.Worksheets("Prueba")
    primera = CLng(hoja.Range("A1").Value)
    segunda = CLng(hoja.Cells(2, 1).Value)
    porNombre = CLng(hoja.Range("PrimeraCaja").Value)

    MsgBox "A1 más A2: " & CStr(primera + segunda)
    MsgBox "Primera por nombre: " & CStr(porNombre)
End Sub
~~~

Sitúa el cursor en LeerCajas y ejecuta. Espera dos mensajes: A1 más A2: 12, y Primera por nombre: 7. Antes de ejecutar otra vez, cambia A1 manualmente a 9 y predice la salida: 14 y 9. La macro no cambia celdas.

Si el editor indica «Subíndice fuera del intervalo» al buscar Prueba, revisa el nombre de la pestaña; si señala Range al buscar PrimeraCaja, revisa el nombre y su referencia. Si una celda contiene texto no convertible, CLng puede producir un error de tipo; devuelve los enteros de práctica. No cambies la seguridad de macros para resolver errores.

### ¿Cuándo usarlo?

Cuando quieras leer parámetros de una hoja de cálculo, usar referencias claras y evitar que una macro dependa de qué hoja tienes abierta.

### Práctica

En tu hoja propia coloca 4 en B1 y 8 en B2, llama SegundaLista al rango B1 y crea otro Sub que lee la primera posición por nombre y la segunda con Cells. Muestra una suma. Predice qué cambia si B2 pasa a 10 y qué no cambia si seleccionas otra hoja antes de ejecutar.

- [Pistas](../practicas/03-pistas.md)
- [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [Worksheet.Range](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheet.range) · [Worksheet.Cells](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheet.cells) · [ThisWorkbook](https://learn.microsoft.com/en-us/office/vba/api/excel.application.thisworkbook) · [Set](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/set-statement). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 02](02-variables-y-funciones-sencillas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 04](04-decisiones-y-arreglos.md)
