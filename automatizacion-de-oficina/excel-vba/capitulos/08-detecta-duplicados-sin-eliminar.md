# 08 · Detecta duplicados sin eliminar

[← Capítulo 07](07-tablas-filtros-y-validacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 09 · Formato condicional y rangos combinados](09-formato-condicional-y-rangos-combinados.md)

**Meta:** Señalar cuáles códigos están repetidos y distinguirlos de datos ausentes, manteniendo todas las filas de origen.

## Antes de empezar: recupera y anticipa

Usa Excel de escritorio para Windows y una copia propia .xlsm sin información real. No habilites macros ajenas ni modifiques configuración de seguridad; Excel web no ejecuta VBA.

Sin consultar el capítulo anterior: Cómo recorres filas y manejas celdas vacías? Qué es igualdad de códigos? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Trim comprueba si el código está vacío; CountIf cuenta coincidencias de códigos alfanuméricos sin distinguir mayúsculas y minúsculas; cuenta coincidencias antes de marcar, no borres filas; una celda vacía no representa código duplicado válido.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de escribir

Una recepción registra códigos de paquetes. Repetir un código puede significar que llegó dos veces o que se registró por error. No debemos decidir qué fila borrar sin saberlo. La macro contará coincidencias y escribirá un aviso en una columna reservada exclusivamente para la práctica.

### Las piezas que vas a usar

- `hoja.Range("A2:A6")` define el rango de códigos. Los dos puntos dentro de la cadena delimitan la primera y la última celda. Un objeto Range puede representar varias celdas. `For Each celda In codigos` recorre cada celda del rango; Dim celda As Range declara su referencia.
- `CStr(celda.Value)` convierte el dato a texto. `Trim` quita los espacios de los extremos para comprobar si está vacío; compararemos únicamente códigos de texto alfanuméricos exactos, sin espacios, comodines ni fórmulas.
- `Application.WorksheetFunction.CountIf(codigos, codigo)` cuenta las celdas de ese rango que coinciden con el código; la coma separa el rango y el criterio. El resultado incluye la propia celda y no distingue mayúsculas/minúsculas para texto. CountIf interpreta * y ? como comodines y otros criterios especiales; por eso solo aceptamos códigos ficticios alfanuméricos sin esos caracteres en este ejemplo. No generalices este conteo a texto arbitrario.
- `celda.Offset(0, 1)` apunta a la celda en la misma fila, una columna a la derecha. Cero indica desplazamiento vertical y uno horizontal; la coma separa ambos. Escribe solo en esa celda de salida con .Value = "Revisar". La columna A no recibe asignaciones.
- `If ... ElseIf ... Else ... End If` decide entre vacío, duplicado (conteo > 1) y único. `Len` devuelve la longitud de un texto. Conserva Option Explicit una sola vez en el módulo.

### ¿Por qué?

Borrar coincidencias automáticamente puede perder datos válidos; distinguir una coincidencia de una decisión de negocio previene pérdidas.

### ¿Para qué?

Para una auditoría inicial de códigos, mientras conservamos los valores originales para revisión humana.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Rango original: códigos intactos → Vacío aparte; si hay más de 1, revisar → Salida separada: revisar coincidencias](../assets/mapa-08.svg)

</details>

### ¿Cómo?

Crea una copia de práctica nueva y una hoja llamada Revision. Escribe en A1:B6 los siguientes datos; deja libre B2:B6 para los avisos.

| Código | Revisión |
|---|---|
| P01 | |
| P02 | |
| P01 | |
| | |
| P03 | |

Predice qué filas mostrarán Revisar, Sin código o Único. Utiliza exclusivamente ese libro ficticio, sin fórmulas en los códigos y sin información previa en B2:B6.

~~~vb
Option Explicit

Sub MarcarCoincidencias()
    Dim hoja As Worksheet
    Dim codigos As Range
    Dim celda As Range
    Dim codigo As String

    Set hoja = ThisWorkbook.Worksheets("Revision")
    Set codigos = hoja.Range("A2:A6")

    For Each celda In codigos
        codigo = CStr(celda.Value)
        If Len(Trim(codigo)) = 0 Then
            celda.Offset(0, 1).Value = "Sin codigo"
        ElseIf Application.WorksheetFunction.CountIf(codigos, codigo) > 1 Then
            celda.Offset(0, 1).Value = "Revisar"
        Else
            celda.Offset(0, 1).Value = "Unico"
        End If
    Next
End Sub
~~~

<details>
<summary>Abre después de registrar tu predicción</summary>

Ejecuta desde el editor. En B2:B6 espera Revisar, Unico, Revisar, Sin codigo, Unico. Verifica que los cinco valores o huecos originales siguen en A2:A6. Cambia P01 de A4 por P04 y repite: A2 y A4 pasan a Unico. Solo sobrescribimos el resultado previo de la columna de salida de este libro de práctica; no hay eliminación de registros. La tabla tiene límite fijo para aprender el mecanismo: no supone detectar filas fuera de ese intervalo.

</details>

Si aparece error 9, comprueba el nombre Revision. Si una fila tiene caracteres especiales, no uses el conteo anterior como prueba de igualdad exacta; deberías definir otra comparación y validarla.

### ¿Cuándo usarlo?

Al revisar un conjunto de identificadores bajo una regla de coincidencia conocida. Antes de retirar filas, hace falta confirmar qué define un duplicado real y preservar la evidencia.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Códigos A1,A1,B2,vacío: marca coincidencias y vacío en columna libre. | Marca todas las coincidencias y clasifica vacío por separado, conservando columna fuente. |
| Intermedio | Códigos M1,M2,M1,M3,M2,vacío: marca todos los miembros repetidos y únicos. | Los miembros de cada grupo se marcan y se distingue código único de ausencia. |
| Difícil | En otra hoja ficticia escribe los códigos alfanuméricos A7, a7, B8 y una celda vacía. Comprueba qué coincidencias reconoce CountIf y registra cómo se diferencia el vacío; conserva intactos los datos originales. | Registra las coincidencias entre A7 y a7, el caso de B8 y la celda vacía por separado; demuestra que los valores originales permanecen iguales. |

[Pistas progresivas](../practicas/08-pistas.md) · [Rectifica tus resultados](../practicas/08-rectifica-tu-solucion.md)

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Trim comprueba si el código está vacío; CountIf cuenta coincidencias de códigos alfanuméricos sin distinguir mayúsculas y minúsculas. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Práctica

En una hoja Matriculas ficticia registra A2:A7 con M11, M22, M11, M33, M22 y una celda vacía. Reserva B2:B7 para la salida. Crea una macro que señale las coincidencias como Consultar, las únicas como Valido y la vacía como Falta dato. Predice cuántas filas estarán en cada categoría. Cambia M11 de A4 a M44 y vuelve a comprobar; no borres ninguna fila.

- [Pistas](../practicas/08-pistas.md)
- [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

Fuentes: [CountIf](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheetfunction.countif) · [Range.Offset](https://learn.microsoft.com/en-us/office/vba/api/excel.range.offset) · [Índice](https://goalkicker.com/ExcelVBABook/). Se consultó el índice de GoalKicker como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 07](07-tablas-filtros-y-validacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 09 · Formato condicional y rangos combinados](09-formato-condicional-y-rangos-combinados.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** En A2:A6 coloca Q1,Q1,q1,R2,vacío; predice los grupos sin borrar registros. Explica el criterio elegido de normalización y por qué no se elimina ninguna fila.
- **7 días:** Lista A2:A7: Z1,z1,Y2,"",Z1,Y3. Decide una política de mayúsculas y vacíos como la de la lección; marca coincidencias sin borrar, registra grupos y recuento.
- **30 días:** Dos códigos tienen misma descripción pero IDs distintos. El informe los marcó duplicados por descripción. Propón comprobar la clave y contrastar dos registros con mismo ID frente a dos con descripción igual.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-08).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../evaluaciones/EVALUACIONES.md#recuperacion-2) desde esa fecha. No empiezan al leer una lección previa.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

## Antes de continuar: evaluación del módulo 2

Acabas de practicar CountIf y vacío. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../evaluaciones/EVALUACIONES.md#modulo-2) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](08-detecta-duplicados-sin-eliminar.md) y repite la [recuperación del módulo](../evaluaciones/EVALUACIONES.md#recuperacion-2).
