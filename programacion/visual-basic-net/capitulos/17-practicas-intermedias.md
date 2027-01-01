# 17 · Prácticas intermedias

[← Capítulo 16](16-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 18 · Prácticas avanzadas](18-practicas-avanzadas.md)

**Meta:** Combinar diccionarios, filtros y funciones sin confundir ausencia, cero ni repetición.

## Antes de empezar

Una asociación registra unidades disponibles y consultas. Un código existente con cero unidades no significa que el código no exista. Prepara una consola desechable como en [01](01-crea-tu-primer-programa.md). Recupera [06: diccionario](06-bucles-y-diccionarios.md), [07: funciones](07-funciones-byval-byref-y-recursion.md) y [09: LINQ](09-genericos-y-linq.md). Sin SDK, traza en papel.

## Las piezas que vas a usar

- TryGetValue devuelve Boolean y escribe el valor en una variable; si es False, informa ausencia aunque el entero valga cero.
- From/Where/Select conserva el orden de la lista y las repeticiones válidas; >= incluye el límite.
- Una Function con ByVal recibe un valor; Return devuelve el resultado. & une textos; CStr convierte un número para mostrarlo.

## Del problema al ejemplo

**Predice primero:** En un catálogo A=0, B=5, consulta A y Z. Una lista 2,4,6,4 debe conservar valores desde 4. Qué diferencia hay entre consultar y filtrar?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Consultar existencia → Filtrar sin eliminar → Comprobar límites](../assets/mapa-17.svg)

~~~vb
Option Strict On
Option Explicit On
Option Infer On
Imports System.Collections.Generic
Imports System.Linq

Module Program
    Sub Main()
        Dim catalogo As New Dictionary(Of String, Integer)
        catalogo.Add("A", 0)
        catalogo.Add("B", 5)
        Dim cantidad As Integer
        If catalogo.TryGetValue("A", cantidad) Then
            Console.WriteLine("Existe: " & CStr(cantidad))
        Else
            Console.WriteLine("Ausente")
        End If
        Dim lista As New List(Of Integer) From {2, 4, 6, 4}
        Dim seleccion = From numero In lista
                        Where numero >= 4
                        Select numero
        For Each numero In seleccion
            Console.WriteLine(numero)
        Next
    End Sub
End Module
~~~

Sale Existe: 0 y luego 4,6,4. Cambia A por Z: sale Ausente; la selección no cambia. Si comparas cantidad con cero en lugar del Boolean, pierdes el caso existente. Restituye A y comprueba que queda 0. Cambia el umbral a 6: solo queda 6.

</details>

## Cuándo utilizarlo

Para consultas y selecciones independientes sobre datos locales; no hagas desaparecer una entrada porque su valor sea cero ni borres repetidos sin una regla.

## Tres retos independientes

Resuelve cada reto en una copia de práctica nueva. Anota predicción, entregable, casos, resultado observado o razonado y ayuda. No consultes la solución primero. Si falta entorno entrega la traza y registra ejecución pendiente.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Catálogo P=0, Q=7. Consulta Q, P, R. | Tres estados diferenciados; conserva origen. |
| Intermedia | Lista 6,8,2,8,10,4. Selecciona entre 4 y 8 inclusive. | Lista en orden, duplicados válidos, recuento original; compara con regla solo extremos. |
| Difícil | Función Tarifa: 0 cajas → cero; 1–5 cajas → 3 por caja; desde 6 inclusive → 3 por caja más 4 una sola vez. Prueba 0,1,5,6,8. | Función y pruebas independientes; detecta cobro repetido de suplemento o límite incorrecto. |

[Pistas progresivas](../practicas/17-pistas.md) · [Rectifica tu solución](../practicas/17-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Catálogo X=0,Y=9, consultas X,Z.
- **7 días:** Lista 1,5,7,5,9; selecciona 5–7.
- **30 días:** Tarifa base 2 por unidad, bono fijo 5 desde 3; prueba 0,2,3,4 y mutante bono repetido.

[Rectificación de los repasos, después de intentarlos](../practicas/17-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno por separado.

**Comprobación:** revisión documental y contrapruebas del modelo de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes: [TryGetValue](https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.dictionary-2.trygetvalue) · [Where](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/queries/where-clause).

[← Capítulo 16](16-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 18 · Prácticas avanzadas](18-practicas-avanzadas.md)
