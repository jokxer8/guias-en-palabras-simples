# 05 · Recorre filas y detecta la última fila

[← Capítulo 04](04-decisiones-y-arreglos.md)

**Meta:** Contar registros de una columna aunque existan espacios vacíos.

## Antes de empezar: recupera y anticipa

Usa Excel de escritorio para Windows y una copia propia .xlsm sin información real. No habilites macros ajenas ni modifiques configuración de seguridad; Excel web no ejecuta VBA.

Sin consultar el capítulo anterior: Cómo lees una celda? Qué diferencia hay entre rango y cantidad? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Cells(Rows.Count,1).End(xlUp).Row localiza última fila usada en columna A; For ... Next recorre; Len o condición evita contar vacíos; encabezado no cuenta.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de escribir

Una biblioteca anota préstamos en una hoja. Algunas filas están vacías porque falta información, y cada día aparecen registros nuevos. En lugar de comprobar una cantidad fija de filas, detectaremos hasta dónde llegan los datos y contaremos las celdas ocupadas. No editaremos datos de la hoja.

### Las piezas que vas a usar

- Retoma Option Explicit, Sub, End Sub, Dim, As Long, Set, ThisWorkbook, Worksheets, Range y MsgBox. El punto accede a una propiedad de un objeto; Set asigna una referencia al objeto, no su contenido.
- `hoja.Rows.Count` devuelve cuántas filas admite esa hoja; no cuántas tienen datos. `hoja.Cells(fila, 1)` representa una celda: fila y columna numéricas separadas por coma; 1 significa A. `.Value` lee su valor.
- `.End(xlUp)` se mueve hacia arriba como Fin + flecha arriba. Si parte de la última fila vacía, llega a la última celda ocupada de esa columna (o a fila 1 si no hay datos). `.Row` devuelve el número de fila de esa celda. La última fila física ocupada necesita un caso aparte, porque End podría saltar a una fila anterior.
- `IsEmpty(valor)` devuelve True si la celda está realmente vacía. `Not` invierte True/False. No considera vacía una fórmula que devuelve texto vacío; en este capítulo usamos exclusivamente textos o celdas vacías reales, sin fórmulas.
- `For fila = 2 To ultima` inicia un bucle con la fila 2 y avanza hasta ultima incluida; Next aumenta de uno en uno y cierra el bloque. Si ultima es menor que 2, no hay vueltas. `total = total + 1` suma una unidad al contador.

### ¿Por qué?

El número de registros cambia; usar siempre cinco filas podría dejar datos fuera o contar huecos como registros.

### ¿Para qué?

Para revisar inventarios, solicitudes y registros de una columna conocida sin modificar el libro.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Busca última fila física de la hoja → Sube hasta el último dato en A → Recorre desde fila 2: cuenta no vacías](../assets/mapa-05.svg)

</details>

### ¿Cómo?

En tu libro desechable LaboratorioVBA.xlsm crea una hoja llamada Prestamos. Escribe Código en A1, L01 en A2, deja A3 vacía y escribe L02 en A4. Agrega el Sub siguiente al módulo existente sin duplicar Option Explicit. El bloque If antes del bucle cubre incluso el caso de la última fila física ocupada.

~~~vb
Option Explicit

Sub ContarPrestamos()
    Dim hoja As Worksheet
    Dim ultima As Long
    Dim fila As Long
    Dim total As Long

    Set hoja = ThisWorkbook.Worksheets("Prestamos")
    If IsEmpty(hoja.Cells(hoja.Rows.Count, 1).Value) Then
        ultima = hoja.Cells(hoja.Rows.Count, 1).End(xlUp).Row
    Else
        ultima = hoja.Rows.Count
    End If

    total = 0
    For fila = 2 To ultima
        If Not IsEmpty(hoja.Cells(fila, 1).Value) Then
            total = total + 1
        End If
    Next fila

    MsgBox "Registros: " & CStr(total)
End Sub
~~~

<details>
<summary>Abre después de registrar tu predicción</summary>

Desde el editor coloca el cursor en ContarPrestamos y ejecuta F5. Predice antes: ultima = 4, registros = 2 (A3 no cuenta). Escribe L03 en A5: espera 3. Borra solo los datos de ejemplo A2:A5, dejando A1: espera 0. Si obtienes un error de subíndice, revisa que la pestaña diga Prestamos. Nunca uses Rows sin especificar la hoja: podría apuntar a otra. En una hoja enorme el bucle podría ser lento; aquí trabajamos con pocos registros propios.

</details>

### ¿Cuándo usarlo?

Cuando una columna identifica registros y la primera fila contiene un encabezado. No sirve para detectar todos los datos de cualquier columna, ni para considerar una fórmula vacía como celda vacía. Si hay grandes huecos, más adelante usaremos tablas y métodos de consulta.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | A1 encabezado, A2 código y A3 vacío; cuenta. | Cuenta solo filas de datos no vacías, excluye encabezado. |
| Intermedio | A2 y A5 contienen códigos, A3/A4 huecos; agrega A6 y verifica. | El salto entre filas no impide contar códigos y el nuevo código incrementa el recuento. |
| Difícil | En copia nueva deja solo encabezado y luego añade código en A4; comprueba que última fila y conteo difieren. | Distingue fila final ocupada y número de códigos, incluso con encabezado solo, sin modificar datos con la macro. |

[Pistas progresivas](../practicas/05-pistas.md) · [Rectifica tus resultados](../practicas/05-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Cells(Rows.Count,1).End(xlUp).Row localiza última fila usada en columna A. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Práctica

Crea la hoja Entregas con A1 Código, A2 E01, A3 E02, A4 y A5 vacías, A6 E03. Escribe una macro que cuente solo las entregas y prediga el resultado si agregas E04 en A7. Conserva todas las celdas.

- [Pistas](../practicas/05-pistas.md)
- [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

Fuentes: [Range.End](https://learn.microsoft.com/en-us/office/vba/api/excel.range.end) · [Worksheet.Cells](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheet.cells) · [IsEmpty](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/isempty-function) · [For...Next](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/fornext-statement). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 04](04-decisiones-y-arreglos.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Coloca encabezado A1 y códigos K en A3, L en A7; calcula última fila y recuento antes y después de vaciar A7.
- **7 días:** resuelve la recuperación de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2), indicando qué parte aplica a For, End(xlUp), última fila y huecos.
- **30 días:** completa la transferencia de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 06](06-hojas-libros-y-referencias-explicitas.md) cuando hayas terminado las prácticas.
