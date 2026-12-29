# 10 · Funciones propias y controles

[← Capítulo 09](09-formato-condicional-y-rangos-combinados.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 11 · Resúmenes, tablas dinámicas y gráficos](11-resumenes-tablas-dinamicas-y-graficos.md)

**Meta:** Separar una regla de cálculo de un control de entrada numérica y distinguir cancelar de introducir cero.

## Antes de empezar

Una imprenta necesita calcular el costo de material. Un procedimiento puede preguntar por cantidad; una Function devuelve el resultado de calcular, sin alterar el libro. Un control de entrada es la parte de la interfaz donde una persona indica una opción; utilizaremos el diálogo numérico y un botón de formulario, no controles ActiveX ni macros descargadas.

**Requisitos y preparación:** [02: variables y funciones](02-variables-y-funciones-sencillas.md), [04: decisiones](04-decisiones-y-arreglos.md), [06: libro explícito](06-hojas-libros-y-referencias-explicitas.md). Recupera qué es un argumento de función y qué diferencia un dato válido de un hueco. Excel de escritorio y copia .xlsm ficticia propia, editor VBA con módulo estándar; usa solo macros que escribes. No cambies seguridad. No se modifican celdas. Si no tienes el entorno, realiza la traza en papel y conserva la ejecución como pendiente.

## Las piezas que vas a usar

- `Function Costo(ByVal cantidad As Double) As Double` define una función propia: argumento numérico llamado cantidad, tipo Double (números con decimales); ByVal pasa una copia del valor y evita que cambiar ese parámetro cambie la variable del llamador. `Costo = cantidad * 12` asigna la respuesta al nombre de la función; * multiplica; End Function cierra.
- `Application.InputBox("Cantidad", Type:=1)` muestra un diálogo de Excel limitado a números. Type:=1 es argumento nombrado Type, con el valor 1 que solicita entrada numérica. Si se cancela devuelve Boolean False, no el número cero.
- `Dim respuesta As Variant` puede contener valores de tipos distintos. `VarType(respuesta) = vbBoolean` detecta tipo booleano. No compares simplemente respuesta con False: cero puede ser convertido y confundirse con cancelación.
- `CDbl(respuesta)` convierte a Double después de descartar cancelación. Se aceptan números de 0 a 100 inclusive (también decimales, una cantidad medida); `<` y `>` excluyen exteriores. `Or` combina condiciones: basta una verdadera. `Exit Sub` sale sin calcular. `MsgBox Costo(cantidad)` muestra el resultado recibido; paréntesis en la llamada contienen el argumento.
- Para agregar un control opcional: en la hoja ficticia, pestaña Desarrollador → Insertar → Controles de formulario → Botón, dibuja un botón y selecciona la macro PreguntarCosto al asignarla. Si no ves Desarrollador, usa directamente la macro desde el editor como en 01; no hace falta cambiar configuración para la práctica. Una Function no es la macro de acción asignada al botón; el Sub coordina la entrada y muestra un resultado.

## Del problema al ejemplo

**Predice primero:** Predice acciones para Cancelar, 0, -1, 2.5, 100 y 101. Cuál sería la diferencia entre cancelar e introducir cero?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Entrada o cancelar; Validar límites; Función devuelve](../assets/mapa-10.svg)

En el editor de VBA de tu libro de prueba, coloca el bloque en un módulo estándar. Ejecuta el Sub indicado desde el editor.

~~~vb
Option Explicit
Function Costo(ByVal cantidad As Double) As Double
    Costo = cantidad * 12
End Function
Sub PreguntarCosto()
    Dim respuesta As Variant
    Dim cantidad As Double
    respuesta = Application.InputBox("Cantidad", Type:=1)
    If VarType(respuesta) = vbBoolean Then
        MsgBox "Cancelado"
        Exit Sub
    End If
    cantidad = CDbl(respuesta)
    If cantidad < 0 Or cantidad > 100 Then
        MsgBox "Fuera de rango"
        Exit Sub
    End If
    MsgBox Costo(cantidad)
End Sub
~~~

Coloca primero Function y Sub en el mismo módulo estándar. Ejecuta PreguntarCosto cinco veces con datos distintos o mediante el botón. Salidas previstas: Cancelar → Cancelado, 0 → 0, -1 → Fuera de rango, 2.5 → 30 (introduce decimal con separador local), 100 → 1200, 101 → Fuera de rango. Prueba otra copia con precio 15 y cantidad 2: resultado 30. Si al introducir cero recibes Cancelado, revisa si se comparó valor con False en vez del tipo; prueba ambos casos. Si el botón no responde, comprueba que pertenece al libro propio y tiene asignado el Sub. No habilites contenido desconocido.

</details>

## Cuándo utilizarlo

Separa una función que calcula de un procedimiento que pregunta, valida y muestra. Un botón facilita ejecutar una acción, pero un control no reemplaza reglas de validación. Evita repetir cálculos en cada evento.

## Tres retos independientes

Empieza cada caso en una copia de práctica nueva y anota la predicción antes de consultar pistas. Entrega el código propio, cada entrada, el resultado observado o razonado y una explicación de la regla utilizada. No uses datos privados. Si no tienes el entorno, no inventes una ejecución.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Función Tarifa: cantidad de 0 a 100 ya validada por el llamador, precio 8. Sub separado para mostrar Tarifa(0), Tarifa(3), Tarifa(100). | Devuelve numérico; muestra tres salidas sin modificar celdas. |
| Intermedia | Control para metraje, tarifa 20 por unidad. Acepta 0..25 inclusive, decimales. Prueba Cancelar, 0, 1.5, 25, 26 y -1. | Function y Sub separados; guarda resultado o aviso; cero debe ser válido y Cancelar no calcula. |
| Difícil | Diálogo de longitud para cortes, precio 4 por unidad, solo de 2 a 10 inclusive. El operador informa que 2 fue rechazado; reproduce con 1,2,5,10,11 y Cancelar. Implementa con función y macro; asigna botón opcional. | Traza cada caso, detecta fallo en límite sin romper interior ni cancelación; no escribe celdas. |

[Pistas progresivas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Tarifa 6, llamada con 0, 2, 2.5.
- **7 días:** Entrada de 0..4 y precio 9; Cancelar,0,2,4,5.
- **30 días:** Precio 3, intervalo 5..9. Se acepta 4 y rechaza 5. Diagnostica sin aceptar cancelación; prueba 4,5,7,9,10,Cancelar.

[Rectificación de los repasos, después de intentarlos](../practicas/10-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 no resuelvo aún; 1 consulté la solución; 2 necesité pistas; 3 sin ayuda; 4 explico y adapto. Registro por separado el entorno y la ayuda recibida. No es la nota acumulativa.

Este tramo 09–12 sigue abierto. El repaso individual se realiza desde este capítulo; la recuperación de módulo comienza después de su evaluación al completar el tramo. No se requiere resolver capítulos pendientes.

**Comprobación:** revisión documental y trazas de diseño de datos, no ejecución en Excel de escritorio con VBA; pendiente de comprobación en ese entorno y de observación con estudiantes. Fuentes oficiales consultadas el 28/12/2026: [Function](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/function-statement) · [Application.InputBox](https://learn.microsoft.com/en-us/office/vba/api/excel.application.inputbox) · [VarType](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/vartype-function).

[← Capítulo 09](09-formato-condicional-y-rangos-combinados.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 11 · Resúmenes, tablas dinámicas y gráficos](11-resumenes-tablas-dinamicas-y-graficos.md)
