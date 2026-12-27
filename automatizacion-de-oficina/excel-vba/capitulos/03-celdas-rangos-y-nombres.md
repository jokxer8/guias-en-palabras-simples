# 03 · Celdas, rangos y nombres

[← Capítulo 02](02-variables-y-funciones-sencillas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 04](04-decisiones-y-arreglos.md)

**Meta:** Leer dos celdas de una hoja propia, acceder por posición o dirección y reconocer un rango con nombre.

## Antes de empezar: recupera y anticipa

Usa Excel de escritorio para Windows y una copia propia .xlsm sin información real. No habilites macros ajenas ni modifiques configuración de seguridad; Excel web no ejecuta VBA.

Sin consultar el capítulo anterior: Qué distingue dato texto y número? Dónde se escribe el procedimiento? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Range("A1") identifica celda por dirección, Cells(fila,columna) por números empezando en 1; .Value lee valor. ThisWorkbook identifica libro con macro.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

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

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Hoja Prueba → A1 y A2 → rango con nombre → leer sin escribir](../assets/mapa-03.svg)

</details>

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

<details>
<summary>Abre después de registrar tu predicción</summary>

Sitúa el cursor en LeerCajas y ejecuta. Espera dos mensajes: A1 más A2: 12, y Primera por nombre: 7. Antes de ejecutar otra vez, cambia A1 manualmente a 9 y predice la salida: 14 y 9. La macro no cambia celdas.

</details>

Si el editor indica «Subíndice fuera del intervalo» al buscar Prueba, revisa el nombre de la pestaña; si señala Range al buscar PrimeraCaja, revisa el nombre y su referencia. Si una celda contiene texto no convertible, CLng puede producir un error de tipo; devuelve los enteros de práctica. No cambies la seguridad de macros para resolver errores.

### ¿Cuándo usarlo?

Cuando quieras leer parámetros de una hoja de cálculo, usar referencias claras y evitar que una macro dependa de qué hoja tienes abierta.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | En hoja propia, escribe 2 en A1 y 6 en A2; lee y muestra suma. | Suma los valores de ambas celdas y registra dirección de origen. |
| Intermedio | En B1=7,B2=5, nombra B1 como Inicio; lee por nombre y B2 por Cells. | La referencia nombrada y Cells apuntan a los datos indicados y permiten comprobar suma. |
| Difícil | En copia nueva compara A1=1 y B1=4; cambia solo B1 por 9 y verifica que lectura de A1 no cambia ni se alteran celdas. | Al variar B1, el resultado de A1 permanece igual y ninguna celda se modifica mediante código. |

[Pistas progresivas](../practicas/03-pistas.md) · [Rectifica tus resultados](../practicas/03-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Range("A1") identifica celda por dirección, Cells(fila,columna) por números empezando en 1. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Práctica

En tu hoja propia coloca 4 en B1 y 8 en B2, llama SegundaLista al rango B1 y crea otro Sub que lee la primera posición por nombre y la segunda con Cells. Muestra una suma. Predice qué cambia si B2 pasa a 10 y qué no cambia si seleccionas otra hoja antes de ejecutar.

- [Pistas](../practicas/03-pistas.md)
- [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [Worksheet.Range](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheet.range) · [Worksheet.Cells](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheet.cells) · [ThisWorkbook](https://learn.microsoft.com/en-us/office/vba/api/excel.application.thisworkbook) · [Set](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/set-statement). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 02](02-variables-y-funciones-sencillas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 04](04-decisiones-y-arreglos.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** En hoja de práctica A1=8 y A2=3; predice la suma y qué dirección corresponde a Cells(2,1).
- **7 días:** resuelve la recuperación de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1), indicando qué parte aplica a Range, Cells y nombre de rango.
- **30 días:** completa la transferencia de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 04](04-decisiones-y-arreglos.md) cuando hayas terminado las prácticas.
