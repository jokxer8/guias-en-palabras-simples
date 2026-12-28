# 09 · Genéricos y LINQ

[← Capítulo 08](08-clases-y-encapsulacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 10 · Archivos, compresión y Using](10-archivos-compresion-y-using.md)

**Meta:** Filtrar una colección tipada sin modificar los originales; distinguir igualdad, inclusión y orden de llegada.

## Antes de empezar

Una biblioteca recibe números de ejemplares disponibles por sección. Queremos ver solo las secciones con existencias suficientes, sin borrar ninguna. Primero seleccionamos el tipo de dato; después escribimos la regla de selección. LINQ es un conjunto de operaciones que permite expresar consultas sobre colecciones.

**Requisitos y preparación:** [05: listas](05-fechas-listas-arreglos-y-enumeraciones.md), [06: bucles](06-bucles-y-diccionarios.md) y [04: decisiones](04-decisiones-y-cortocircuito.md). Recupera: explica qué distingue Integer de String y por qué cada elemento se recorre sin modificar el origen. Usa el proyecto de consola de [01](01-crea-tu-primer-programa.md), con SDK ya disponible. Si no tienes el entorno, realiza la traza en papel y conserva la ejecución como pendiente.

## Las piezas que vas a usar

- Un genérico recibe un tipo como parámetro: `List(Of Integer)` acepta enteros; `List(Of String)` acepta textos. `Of` indica ese tipo, no un valor. `New` crea la lista, las llaves contienen los datos iniciales y las comas separan sus elementos. El compilador controla el tipo con Option Strict On.
- `Imports System.Collections.Generic` y `Imports System.Linq` hacen visibles nombres de colecciones y operaciones de consulta; se colocan después de las opciones y antes del módulo.
- `From cantidad In stock` significa «para cada cantidad en stock», como For Each. `Where cantidad >= 5` conserva solo entradas que cumplen la condición; >= incluye igualdad (5), mayor (8) pero no inferior (3). `Select cantidad` define qué entrega cada elemento. No elimina ni ordena los datos fuente.
- `Dim elegidas = ...` usa inferencia (Option Infer On). La consulta sin materializar se evalúa al recorrerla; aquí no cambiamos el origen antes del recorrido. `For Each ... Next` muestra cada resultado con Console.WriteLine; los paréntesis contienen el argumento.
- Una consulta de textos puede usar `Where nombre = "A"`; en este capítulo solo se emplean textos mayúsculos exactos. No reducimos repeticiones automáticamente: dos filas iguales pueden ser dos registros válidos.

## Del problema al ejemplo

**Predice primero:** Para stock 3, 5, 8, 5, 1, anota qué elementos salen y en qué orden. Qué quedaría si Where usara = en vez de >=? Antes de ver resultados, dibuja las dos listas.

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Colección tipada; Regla de selección; Resultado sin borrar](../assets/mapa-09.svg)

En Program.vb sustituye únicamente el código de práctica de tu proyecto; luego usa dotnet run.

~~~vb
Option Strict On
Option Explicit On
Option Infer On
Imports System.Collections.Generic
Imports System.Linq
Module Program
    Sub Main()
        Dim stock As New List(Of Integer) From {3, 5, 8, 5, 1}
        Dim elegidas = From cantidad In stock
                       Where cantidad >= 5
                       Select cantidad
        For Each cantidad In elegidas
            Console.WriteLine(cantidad)
        Next
        Console.WriteLine(stock.Count)
    End Sub
End Module
~~~

Se construye una lista de cinco posiciones; la consulta define la regla, el bucle la ejecuta y la última línea consulta el recuento original. Salida prevista por líneas: 5, 8, 5, 5 (la última es el recuento, no una selección). Cambia el umbral a 8: sale 8 y el recuento sigue 5. Una regla = 5 pierde el 8 aunque parezca correcta para datos que solo contienen el límite. Si un resultado pierde una repetición, verifica la lista original y cada condición, no borres elementos para ajustar la salida.

</details>

## Cuándo utilizarlo

Usa genéricos para mantener tipos y LINQ para consultas legibles. Un bucle explícito es una alternativa cuando necesitas varias decisiones o efectos; no supongas que una consulta ordena, elimina duplicados o congela resultados.

## Tres retos independientes

Empieza cada caso en una copia de práctica nueva y anota la predicción antes de consultar pistas. Entrega el código propio, cada entrada, el resultado observado o razonado y una explicación de la regla utilizada. No uses datos privados. Si no tienes el entorno, no inventes una ejecución.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Lista de cajas 2, 4, 7, 3. Conserva las de al menos cuatro; muestra el recuento original. | Entrega lista tipada, consulta y salida por orden; conserva cuatro entradas. |
| Intermedia | Lista de turnos A,B,A,C,B; selecciona únicamente B. Conserva cada aparición de B. | Entrega selección ordenada, recuento original y justifica por qué no es lista de valores únicos. |
| Difícil | Valores 9,4,6,2,6,7. Selecciona los comprendidos entre 4 y 7 inclusive; distingue ambos límites, interior y repetición. Un compañero obtiene 4,7; localiza qué condición falla. | Entrega consulta, traza por elemento y prueba con límites e interior; sin eliminar datos. |

[Pistas progresivas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Lista 1,3,5,3,0; selecciona >=3 y conserva origen.
- **7 días:** Lista A,C,A,B; selecciona A, cuenta las apariciones mediante For Each y contador.
- **30 días:** Lista 0,2,8,3,4; regla >0 y <=3. Un sistema acepta 0. Diagnostica y verifica.

[Rectificación de los repasos, después de intentarlos](../practicas/09-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 no resuelvo aún; 1 consulté la solución; 2 necesité pistas; 3 sin ayuda; 4 explico y adapto. Registro por separado el entorno y la ayuda recibida. No es la nota acumulativa.

Este tramo 09–12 sigue abierto. El repaso individual se realiza desde este capítulo; la recuperación de módulo comienza después de su evaluación al completar el tramo. No se requiere resolver capítulos pendientes.

**Comprobación:** revisión documental y trazas de diseño de datos, no ejecución en SDK .NET para Visual Basic; pendiente de comprobación en ese entorno y de observación con estudiantes. Fuentes oficiales consultadas el 28/12/2026: [Genéricos](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/data-types/generic-types) · [Where](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/queries/where-clause).

[← Capítulo 08](08-clases-y-encapsulacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 10 · Archivos, compresión y Using](10-archivos-compresion-y-using.md)
