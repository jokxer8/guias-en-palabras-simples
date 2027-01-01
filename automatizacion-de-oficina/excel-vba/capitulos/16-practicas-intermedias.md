# 16 · Prácticas intermedias

[← Capítulo 15](15-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 17 · Prácticas avanzadas](17-practicas-avanzadas.md)

**Meta:** Recorrer filas, distinguir visibilidad de datos y señalar todas las coincidencias sin borrar.

## Antes de empezar

En una lista de préstamos puede haber una fila vacía y códigos repetidos. Un informe confiable distingue último registro, registros visibles y coincidencias. No elimina filas originales ni supone que una tabla filtrada ha perdido los demás datos.

**Preparación:** Crea un libro local de práctica .xlsm como en [01](01-crea-una-macro-de-practica-segura.md), hoja Ensayo, escribe sus datos y pega el ejemplo en un módulo del editor VBA. Cada reto usa una hoja nueva; no habilites macros de origen desconocido. Puedes trazar resultados en papel si no hay entorno.

## Las piezas que vas a usar

- [05](05-recorre-filas-y-detecta-la-ultima-fila.md): hoja.Cells(hoja.Rows.Count, 1).End(xlUp).Row ubica última fila ocupada de la columna A. For...Next recorre incluso huecos; omítelos con If.
- [06](06-hojas-libros-y-referencias-explicitas.md): califica ThisWorkbook.Worksheets; [07](07-tablas-filtros-y-validacion.md): ListObject y AutoFilter cambia qué filas ves, no borra filas. Para construir tabla usa Insertar → Tabla, con encabezados y nombre visible en Diseño de tabla.
- [08](08-detecta-duplicados-sin-eliminar.md): WorksheetFunction.CountIf(rango, criterio) cuenta coincidencias; no diferencia mayúsculas/minúsculas. Marca ambas filas repetidas. Elige códigos alfanuméricos simples (sin comodines * o ?); "" marca ausencia de texto. No borres entrada.

## Del problema al ejemplo

**Predice primero:** En hoja Ensayo, A1 encabezado Código, A2 X7, A3 vacío, A4 Y2, qué última fila y cuántos códigos?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Ubicar última fila → Contar sin huecos → Marcar sin borrar](../assets/mapa-16.svg)

~~~vb
Option Explicit
Sub ContarCodigos()
    Dim hoja As Worksheet
    Dim fila As Long, ultima As Long, contador As Long
    Set hoja = ThisWorkbook.Worksheets("Ensayo")
    ultima = hoja.Cells(hoja.Rows.Count, 1).End(xlUp).Row
    For fila = 2 To ultima
        If hoja.Cells(fila, 1).Value <> "" Then
            contador = contador + 1
        End If
    Next fila
    MsgBox contador
End Sub
~~~

Última fila 4, contador 2. Rellenar A3 con Z9 mantiene última 4 pero cambia contador a 3. Si borras ambos datos A2/A4 dejando solo encabezado, última 1 y contador cero. No uses ultima-1 como número de códigos.

</details>

## Cuándo utilizarlo

Estas prácticas sirven para listas internas con datos ficticios. No desactives seguridad de macros ni toques otros libros. No uses CountIf con códigos arbitrarios que incluyan comodines.

## Tres retos independientes

Anota predicción, procedimiento, resultados, ayuda recibida y razón de tu decisión. Conserva el proyecto o la traza. No consultes la solución antes del intento ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Hoja Prestamos: A1 Código, A2 M1, A3 vacío, A4 vacío, A5 R9, A6 T4. Ensayo adicional solo encabezado. | Última fila y contador de códigos para ambos ensayos, sin modificar entradas. |
| Intermedia | Hoja Lista, tabla Registros A1:B5, encabezados Codigo y Estado; L1/Abierto, L2/Cerrado, L3/Abierto, L4/Cerrado. Filtra Estado Abierto, después Cerrado, después quitar filtro. | Anota visibles con códigos y total de datos siempre 4; conserva tabla. |
| Difícil | Hoja Codigos A1 Código, A2 A7, A3 vacío, A4 B2, A5 a7, A6 C3, A7 B2. Marca B2:B7 como Repetido, Único o Vacío. | Macro con seis etiquetas; verifica ambos miembros de cada coincidencia y preserva entradas. |

[Pistas progresivas](../practicas/16-pistas.md) · [Rectifica tu solución](../practicas/16-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Encabezado, A2 vacío, A3 X, A4 Z; última y contador.
- **7 días:** Tabla Estado: P1/Activo, P2/Inactivo, P3/Activo; filtra Inactivo y después quita filtro.
- **30 días:** A2:A6 Q1,q1,vacío,Q3,Q3; marca todas las coincidencias y contrasta algoritmo solo hacia atrás.

[Rectificación de los repasos, después de intentarlos](../practicas/16-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno por separado.

**Comprobación:** revisión documental y contrapruebas de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes oficiales: [Referencia 1](https://learn.microsoft.com/en-us/office/vba/api/excel.range.autofilter) · [Referencia 2](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheetfunction.countif).

[← Capítulo 15](15-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 17 · Prácticas avanzadas](17-practicas-avanzadas.md)
