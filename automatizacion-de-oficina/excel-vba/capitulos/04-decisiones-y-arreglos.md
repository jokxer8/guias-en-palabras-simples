# 04 · Decisiones y arreglos

[← Capítulo 03](03-celdas-rangos-y-nombres.md)

**Meta:** Guardar varias cantidades en una sola estructura y clasificar registros según una condición.

## Antes de empezar: recupera y anticipa

Usa Excel de escritorio para Windows y una copia propia .xlsm sin información real. No habilites macros ajenas ni modifiques configuración de seguridad; Excel web no ejecuta VBA.

Sin consultar el capítulo anterior: Qué diferencia hay entre índice y dato? Cómo declaras una variable? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Dim con límites declara arreglo, If/ElseIf/Else decide, And une condiciones, < compara; revisa límites antes de acceder, VBA no garantiza cortocircuito con And.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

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

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Tres cantidades → arreglo con índices → comparar con mínimo → clasificar registro](../assets/mapa-04.svg)

</details>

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

<details>
<summary>Abre después de registrar tu predicción</summary>

Prueba desde el editor con indice = 2. Como guarda 2 y es menor que 4, debe aparecer «Reponer estante 2». Antes de volver a ejecutar, predice con estas entradas:

</details>

<details>
<summary>Abre después de registrar tu predicción</summary>

| Índice | Resultado esperado |
|---:|---|
| 1 | Estante suficiente: 1 |
| 2 | Reponer estante 2 |
| 3 | Estante suficiente: 3 |
| 4 | Posición inválida |

</details>
La primera condición comprueba ambos límites sin acceder a una posición inválida. ElseIf no evalúa cajas(indice) si la primera condición fue verdadera. Si ves un error de subíndice en otro código, revisa los límites antes de acceder al arreglo, no inventes una posición. Al cambiar cajas(2) a 4 se cumple el mínimo y no se solicita reposición.

### ¿Cuándo usarlo?

Usa arreglos pequeños cuando tengas varios valores del mismo tipo y condiciones para establecer una categoría. Para listas de longitud variable o recorridos de hojas aprenderemos otros mecanismos más adelante.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Arreglo de tres valores 4,1,6 mínimo 3; clasifica segundo. | Accede al índice válido y lo clasifica comparando con mínimo. |
| Intermedio | Arreglo 2,3,5 con posiciones 1–3; prueba posición 0,3,4. | Posiciones 0 y 4 se comprueban antes de consultar el arreglo, sin error fuera de rango. |
| Difícil | Con arreglo 0,5,2 y mínimo 2, prueba posiciones válidas y -1; muestra estado e inválido sin acceder fuera de límites. | Distingue mínimo inclusivo, cantidad insuficiente e índice negativo sin acceder a posición inválida. |

[Pistas progresivas](../practicas/04-pistas.md) · [Rectifica tus resultados](../practicas/04-rectifica-tu-solucion.md)

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Dim con límites declara arreglo, If/ElseIf/Else decide, And une condiciones, < compara. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Práctica

Imagina tres existencias de lápices: 6, 1 y 3, con mínimo 3. Guarda los datos en un arreglo y crea un Sub que distingue índice inválido, falta de lápices y existencia suficiente. Predice qué pasa con las posiciones 2, 3 y 0. Cambia una cantidad para que valga exactamente el mínimo y explica por qué no debe marcarse como insuficiente.

- [Pistas](../practicas/04-pistas.md)
- [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [Arreglos en VBA](https://learn.microsoft.com/en-us/office/vba/language/concepts/getting-started/using-arrays) · [If...Then...Else](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/ifthenelse-statement) · [LBound](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/lbound-function) · [UBound](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/ubound-function). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 03](03-celdas-rangos-y-nombres.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** En arreglo 3,1,8 con mínimo 3, clasifica posiciones 1,2,3 y 4 sin leer la inválida. Justifica la comprobación del índice antes de consultar el valor.
- **7 días:** Un arreglo de posiciones 1 a 3 contiene 5,0,9. Diseña If/Else para comprobar posición válida antes de leer y notificar si su valor supera o iguala 5; prueba 0,1,3,4.
- **30 días:** El código comprueba valor antes de comprobar la posición y la posición 4 causa fallo. Describe qué condición va primero y por qué; no intentes leer una posición inexistente.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-04).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../evaluaciones/EVALUACIONES.md#recuperacion-1) desde esa fecha. No empiezan al leer una lección previa.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

## Antes de continuar: evaluación del módulo 1

Acabas de practicar If, Else y límites de arreglo. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../evaluaciones/EVALUACIONES.md#modulo-1) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](04-decisiones-y-arreglos.md) y repite la [recuperación del módulo](../evaluaciones/EVALUACIONES.md#recuperacion-1).

**Siguiente:** [Siguiente · capítulo 05](05-recorre-filas-y-detecta-la-ultima-fila.md) cuando hayas terminado las prácticas.
