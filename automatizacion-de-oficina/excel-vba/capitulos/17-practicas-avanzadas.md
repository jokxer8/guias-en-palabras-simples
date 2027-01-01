# 17 · Prácticas avanzadas

[← Capítulo 16](16-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Portada](../README.md)

**Meta:** Construir un reporte verificable por categoría, preservar filas y detectar suma incorrecta u origen obsoleto.

## Antes de empezar

Una cooperativa registra ventas. Necesita sumar importes y comprobar que el informe conserva cada venta, incluso las repetidas y de importe cero. Crea libro propio .xlsm como [01](01-crea-una-macro-de-practica-segura.md), hojas Datos y Resumen; nunca deshabilites seguridad. Repasa [06](06-hojas-libros-y-referencias-explicitas.md), [07](07-tablas-filtros-y-validacion.md) y [11](11-resumenes-tablas-dinamicas-y-graficos.md). Puedes entregar traza sin Excel.

## Las piezas que vas a usar

- ThisWorkbook fija el libro del código; Worksheets selecciona hoja. Range indica celdas; Value lee/escribe valores. WorksheetFunction.SumIf suma por el criterio indicado.
- La tabla dinámica agrupa por categoría, Valores debe usar Suma; Contar mide registros, no importes. Una fila cero sigue siendo registro. Si cambia origen, actualiza y verifica que cubra todas las filas.
- El gráfico resume la tabla; conserva una comprobación manual independiente. No sobrescribas celdas de Datos; escribe resultados únicamente en Resumen.

## Del problema al ejemplo

**Predice primero:** Datos A1:B5 encabezados Categoria/Importe; A2 Norte/3, A3 Sur/0, A4 Norte/3, A5 Sur/8. Anticipa sumas, recuentos y total. Qué cambia si Contar sustituye a Suma?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Conservar origen → Sumar por grupo → Validar reporte](../assets/mapa-17.svg)

~~~vb
Option Explicit
Sub Revisar()
    Dim datos As Worksheet, resumen As Worksheet
    Set datos = ThisWorkbook.Worksheets("Datos")
    Set resumen = ThisWorkbook.Worksheets("Resumen")
    resumen.Range("A1").Value = "Norte"
    resumen.Range("B1").Value = Application.WorksheetFunction.SumIf(datos.Range("A2:A5"), "Norte", datos.Range("B2:B5"))
    resumen.Range("A2").Value = "Sur"
    resumen.Range("B2").Value = Application.WorksheetFunction.SumIf(datos.Range("A2:A5"), "Sur", datos.Range("B2:B5"))
End Sub
~~~

Norte 6, Sur 8, total 14, dos filas por grupo. En Resumen no hay encabezado para esas dos filas; son la comprobación independiente. Crea tabla dinámica desde Datos A1:B5 en Resumen A5, Categoría en Filas e Importe en Valores, Suma. Inserta gráfico de columnas según 11. Cambia Sur/0 a Sur/5 en una copia, actualiza tabla y repite macro: Sur 13, Norte 6, total 19. Si aparece 2 y 2, es Contar; si Sur queda en 8, revisa actualización. No borres venta repetida.

</details>

## Cuándo utilizarlo

Para reportes de datos ficticios y revisiones independientes; no ejecutes código en libros ajenos ni supongas que un gráfico actualizado garantiza que su origen incluye nuevas filas.

## Tres retos independientes

Resuelve cada reto en una copia de práctica nueva. Anota predicción, entregable, casos, resultado observado o razonado y ayuda. No consultes la solución primero. Si falta entorno entrega la traza y registra ejecución pendiente.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Datos A1:B5, encabezados Categoria/Importe; A/4,B/0,A/9,B/2. | Macro de sumas en Resumen; suma por grupo, total y recuento, origen intacto. |
| Intermedia | Tabla A1:B5: Este/5,Oeste/1,Este/5,Oeste/0. Agrega Este/7 en fila 6 en copia. | Tabla dinámica, gráfico y comprobación independiente antes/después. Amplía origen o usa tabla; preserva filas repetidas y cero. |
| Difícil | Reporte de inventario ficticio A1:B6: Caja/0,Papel/4,Caja/7,Papel/4,Caja/2. Agrega Caja/3 en fila 7 en copia. El reporte anterior dice Caja=3, Papel=2. | Macro que resume ambas categorías con rango completo; tabla dinámica y gráfico. Diagnostica Suma/Contar, actualiza origen, contrasta totales y conserva datos. Entrega traza reproducible y evidencia del libro solo si ejecutado. |

[Pistas progresivas](../practicas/17-pistas.md) · [Rectifica tu solución](../practicas/17-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** A/0,A/3,B/2: suma, recuento, total.
- **7 días:** C/5,D/1,C/5; añade D/4. Contrasta total con recuento.
- **30 días:** Tabla E/2,F/3; agrega E/8; informe dice E=2,F=1. Corrige agregación y rango.

[Rectificación de los repasos, después de intentarlos](../practicas/17-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno por separado.

## Cierre del recorrido

Resuelve la [evaluación final](../evaluaciones/EVALUACIONES.md#evaluacion-final) sin mirar la rectificación: demuestra los criterios esenciales y registra tu procedimiento, pruebas y límites. Ayuda: capítulos previos, pistas después del intento. Usa la [rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md), con 80 orientativo y todos los esenciales. Si falta evidencia, vuelve al capítulo de refuerzo indicado en la evaluación. Consulta la [rectificación](../evaluaciones/RECTIFICA-EVALUACIONES.md#evaluacion-final) después del intento y repite la recuperación. La ruta editorial termina; el aprendizaje y mantenimiento continúan. No certifica nivel profesional.

**Comprobación:** revisión documental y contrapruebas del modelo de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes: [SumIf](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheetfunction.sumif) · [PivotTable](https://learn.microsoft.com/en-us/office/vba/api/excel.pivottable).

[← Capítulo 16](16-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Portada](../README.md)
