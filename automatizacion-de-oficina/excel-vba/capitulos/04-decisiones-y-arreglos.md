# 04 · Decisiones y arreglos

[← Capítulo 03](03-celdas-rangos-y-nombres.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Recorre filas y detecta la última fila

**Meta:** Guardar varias cantidades en una sola estructura y clasificar registros según una condición.

## Antes de escribir

En el archivador hay tres estantes: el primero tiene 7 cajas, el segundo 2 y el tercero 5. Queremos detectar cuáles necesitan atención si el mínimo son 4 cajas. Antes de recorrer cientos de filas vamos a manejar tres cantidades de forma controlada y decidir cómo clasificarlas.

### Las piezas que vas a usar

- Un **arreglo** contiene varios valores del mismo tipo, identificados por posiciones llamadas índices. `Dim cajas(1 To 3) As Long` declara un arreglo de tres enteros Long: To señala el límite superior incluido, y los paréntesis rodean sus límites. Especificar ambos límites evita depender del índice inicial predeterminado.
- `cajas(1) = 7` guarda 7 en la primera posición. `cajas(2)` accede a la segunda. Cambiar una posición no cambia automáticamente las demás. No confundas el índice con el valor guardado.
- Usa `Dim minimo As Long` y `minimo = 4`. Los operadores `<` (menor que), `>` (mayor que), `<=` (menor o igual) y `>=` (mayor o igual) comparan números y producen True o False. En una condición, = compara igualdad; fuera de ella suele asignar.
- `If condición Then` inicia un bloque que se ejecuta si la condición es verdadera. `ElseIf` prueba otra condición si la anterior fue falsa; `Else` se usa cuando las anteriores no se cumplen. `End If` termina el bloque.
- En VBA `And` exige ambas condiciones verdaderas y `Or` al menos una. A diferencia de Visual Basic .NET, VBA no tiene AndAlso ni OrElse para cortocircuito. Si necesitáramos comprobar un divisor antes de dividir, usaríamos un If dentro de otro.
- Conserva Option Explicit, Sub, End Sub, MsgBox, & (unión de texto), CStr (conversión a texto), comillas y sangría. Las dos funciones `LBound(cajas)` y `UBound(cajas)` devuelven respectivamente el primer y último índice del arreglo; no devuelven las cantidades guardadas.

### ¿Por qué?

Una lista fija de datos relacionados se entiende mejor con un arreglo. La condición permite separar registros que merecen atención de los que cumplen la regla.

### ¿Para qué?

Para automatizar avisos de cantidades insuficientes antes de aprender a recorrer filas.

![Tres cantidades → arreglo con índices → comparar con mínimo → clasificar registro](../assets/mapa-04.svg)

### ¿Cómo?

En el módulo de LaboratorioVBA.xlsm agrega este Sub después del cierre de los anteriores. Conserva Option Explicit una sola vez. Declaramos los valores iniciales y un índice (2) para elegir un estante; luego verificamos primero los límites y, si es seguro, comparamos sus cajas con el mínimo. Todavía no se recorre automáticamente cada registro: probaremos cada índice manualmente. Los datos son ficticios y no se escriben en la hoja.

~~~vb
Option Explicit

Sub RevisarEstante()
    Dim cajas(1 To 3) As Long
    Dim minimo As Long
    Dim indice As Long

    cajas(1) = 7
    cajas(2) = 2
    cajas(3) = 5
    minimo = 4
    indice = 2

    If indice < LBound(cajas) Or indice > UBound(cajas) Then
        MsgBox "Posición inválida"
    ElseIf cajas(indice) < minimo Then
        MsgBox "Reponer estante " & CStr(indice)
    Else
        MsgBox "Estante suficiente: " & CStr(indice)
    End If
End Sub
~~~

Prueba desde el editor con indice = 2. Como guarda 2 y es menor que 4, debe aparecer «Reponer estante 2». Antes de volver a ejecutar, predice con estas entradas:

| Índice | Resultado esperado |
|---:|---|
| 1 | Estante suficiente: 1 |
| 2 | Reponer estante 2 |
| 3 | Estante suficiente: 3 |
| 4 | Posición inválida |

La primera condición comprueba ambos límites sin acceder a una posición inválida. ElseIf no evalúa cajas(indice) si la primera condición fue verdadera. Si ves un error de subíndice en otro código, revisa los límites antes de acceder al arreglo, no inventes una posición. Al cambiar cajas(2) a 4 se cumple el mínimo y no se solicita reposición.

### ¿Cuándo usarlo?

Usa arreglos pequeños cuando tengas varios valores del mismo tipo y condiciones para establecer una categoría. Para listas de longitud variable o recorridos de hojas aprenderemos otros mecanismos más adelante.

### Práctica

Imagina tres existencias de lápices: 6, 1 y 3, con mínimo 3. Guarda los datos en un arreglo y crea un Sub que distingue índice inválido, falta de lápices y existencia suficiente. Predice qué pasa con las posiciones 2, 3 y 0. Cambia una cantidad para que valga exactamente el mínimo y explica por qué no debe marcarse como insuficiente.

- [Pistas](../practicas/04-pistas.md)
- [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [Arreglos en VBA](https://learn.microsoft.com/en-us/office/vba/language/concepts/getting-started/using-arrays) · [If...Then...Else](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/ifthenelse-statement) · [LBound](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/lbound-function) · [UBound](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/ubound-function). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 03](03-celdas-rangos-y-nombres.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Recorre filas y detecta la última fila
