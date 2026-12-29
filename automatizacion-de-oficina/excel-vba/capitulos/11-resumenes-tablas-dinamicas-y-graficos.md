# 11 · Resúmenes, tablas dinámicas y gráficos

[← Capítulo 10](10-funciones-propias-y-controles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 12 · Archivos y propiedades](12-archivos-y-propiedades.md)

**Meta:** Resumir importes por categoría y verificar que tabla dinámica y gráfico representan la suma, no el recuento.

## Antes de empezar

Una feria vende productos de dos categorías. Un listado de cinco ventas es difícil de interpretar; un resumen agrupa registros y calcula un indicador. La tabla dinámica permite cambiar agrupación y operación sin alterar los datos; el gráfico representa ese resultado.

**Requisitos y preparación:** [03: rangos](03-celdas-rangos-y-nombres.md), [06: hojas](06-hojas-libros-y-referencias-explicitas.md), [07: tablas](07-tablas-filtros-y-validacion.md). Libro .xlsm propio, hojas Datos y Resumen vacías; usa tabla de práctica ficticia, no tus hojas reales.

## Las piezas que vas a usar

- A1:B5 es un rango rectangular de encabezados y filas. Cada fila registra una venta; no se elimina si repite un valor.
- WorksheetFunction.SumIf(rango, criterio, rango_suma) suma importes cuando la categoría coincide; la coma separa argumentos; el criterio es texto. Distingue suma (importe) de recuento (cantidad de filas).
- Una tabla dinámica tiene origen (filas completas), campos de filas (categoría), valores (importe) y operación de agregación (Suma, no Contar). El total general debe coincidir con suma de origen.
- En la interfaz de Excel, selecciona los datos → Insertar → Tabla dinámica → elige hoja Resumen (por ejemplo A5). Arrastra Categoría a Filas e Importe a Valores; si aparece Contar, cambia Configuración del campo de valor a Suma. No combines celdas dentro del origen. Después selecciona el cuerpo de la tabla dinámica → Insertar → Gráfico dinámico → columnas. Eje horizontal categoría, vertical importe; no compares etiquetas sin escala.
- Actualizar vuelve a leer el origen; si se agrega una fila fuera del rango, debes ampliar origen o usar una tabla de Excel como en 07. Conserva la tabla base.

## Del problema al ejemplo

**Predice primero:** Datos A1:B5: encabezados Categoría e Importe; filas Norte/4, Sur/2, Norte/7, Sur/0. Cuántas ventas hay por zona y cuál es la suma? Puede coincidir el recuento de dos filas con total de dos pesos?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Filas de ventas → Sumar por categoría → Verificar tabla y gráfico](../assets/mapa-11.svg)

Escribe los datos de la predicción en hoja Datos. En el módulo estándar ejecuta solo la macro propia; muestra la suma independiente sin escribir celdas.

~~~vb
Option Explicit
Sub RevisarNorte()
    Dim hoja As Worksheet
    Set hoja = ThisWorkbook.Worksheets("Datos")
    MsgBox Application.WorksheetFunction.SumIf(hoja.Range("A2:A5"), "Norte", hoja.Range("B2:B5"))
End Sub
~~~

Crea ahora la tabla dinámica y gráfico según las instrucciones arriba (origen A1:B5).

La macro debe mostrar 11; tabla muestra Norte 11 y Sur 2, total general 13. La cuenta de filas por zona es 2 y 2; solo Sur coincide por casualidad con importe. El gráfico debe destacar Norte. En una copia cambia la última venta Sur de 0 a 9, actualiza la tabla y vuelve a comprobar: Sur 11, total 22. Si Norte sale 2 revisa operación Contar; si Sur no cambia, comprueba actualización. Si la macro da error, revisa nombre exacto de hoja y que los importes sean numéricos.

</details>

## Cuándo utilizarlo

Para resumir datos por categoría, período o área. Un gráfico no sustituye comprobar el origen y la agregación. No uses rangos que omitan registros nuevos ni modifiques originales durante el análisis.

## Tres retos independientes

Resuelve con casos ficticios en una copia propia nueva. Anota predicción, procedimiento, resultado observado o razonado, pruebas y explicación de tu decisión. No consultes las claves antes de intentar, ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Datos encabezados Categoría/Importe; filas A/2, B/3, A/8. Crea tabla resumen y gráfica. | Suma por grupo, total general y comprobación independiente de A; origen intacto. |
| Intermedia | Filas Este/0, Oeste/5, Este/4, Oeste/5. Cambia el segundo Oeste (última fila) a 7 en una copia y actualiza. | Compara ambos cortes, incluye repetición válida y total; explica por qué no es un duplicado a borrar. |
| Difícil | Reporte dice que A y B son iguales. Filas A/3, A/8, B/1, B/2. Crea resumen y gráfico para comparar importes, agrega A/4 al final en copia y comprueba origen ampliado. | Identifica si se contó o se omitió fila; demuestra valores y total correctos antes/después. |

[Pistas progresivas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Filas R/1,R/9,S/2: suma por grupo y total.
- **7 días:** Filas C/0,D/5,C/3,D/5: compara suma y recuento, conserva datos.
- **30 días:** Un nuevo registro Z/6 no aparece: origen contiene Z/2,W/3. Explica cómo verificar rango, refrescar y comprobar total.

[Rectificación de los repasos, después de intentarlos](../practicas/11-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra el entorno y ayuda por separado.

El tramo 09–12 sigue abierto. La recuperación acumulativa comienza al completar su evaluación; practica ahora solo conceptos disponibles.

**Comprobación:** revisión documental y contrapruebas de diseño, no ejecución en Excel de escritorio con VBA. Sin observación con estudiantes. Fuentes oficiales consultadas el 29/12/2026: [SumIf](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheetfunction.sumif) · [PivotTable](https://learn.microsoft.com/en-us/office/vba/api/excel.pivottable) · [PivotCaches.Create](https://learn.microsoft.com/en-us/office/vba/api/excel.pivotcaches.create).

[← Capítulo 10](10-funciones-propias-y-controles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 12 · Archivos y propiedades](12-archivos-y-propiedades.md)
