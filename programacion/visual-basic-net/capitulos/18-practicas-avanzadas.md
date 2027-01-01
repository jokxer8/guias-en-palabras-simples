# 18 · Prácticas avanzadas

[← Capítulo 17](17-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Portada](../README.md)

**Meta:** Construir y comprobar una aplicación de inventario con estado protegido, informe y pruebas de rechazo.

## Antes de empezar

Una caja de material escolar tiene límite y cada movimiento debe respetarlo. Prepara consola local como [01](01-crea-tu-primer-programa.md), repasa [08: encapsulación](08-clases-y-encapsulacion.md), [10: archivos](10-archivos-compresion-y-using.md) y [15: pruebas](15-pruebas-mantenimiento-y-extensiones.md). No uses bases reales. En papel registra estado antes/después si no hay SDK.

## Las piezas que vas a usar

- Private protege un campo; ReadOnly Property con Get deja consultar sin asignar. New crea instancias independientes.
- Método Boolean rechaza sin cambiar estado; verifica cantidad > 0 y compara contra capacidad restante antes de sumar.
- File.Exists distingue archivo presente y ausente; WriteAllText escribe texto y reemplaza si ya existe, por eso protege el destino; Path.Combine une carpeta y nombre (10). Usa solo carpeta nueva. Console.WriteLine permite conservar traza.
- Una prueba tiene esperado independiente (15). No uses el valor calculado para construir el esperado.

## Del problema al ejemplo

**Predice primero:** Capacidad 5, comienza vacío; solicita 3, 3, 2 y 0. Traza aceptación y estado de cada movimiento. Otro objeto inicia vacío.

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Validar movimiento → Conservar estado → Comprobar informe](../assets/mapa-18.svg)

~~~vb
Option Strict On
Class Caja
    Private cantidad As Integer = 0
    Public ReadOnly Property Saldo As Integer
        Get
            Return cantidad
        End Get
    End Property
    Public Function Agregar(ByVal unidades As Integer) As Boolean
        If unidades <= 0 OrElse unidades > 5 - cantidad Then
            Return False
        End If
        cantidad = cantidad + unidades
        Return True
    End Function
End Class
Module Program
    Sub Main()
        Dim una As New Caja()
        Console.WriteLine(una.Agregar(3))
        Console.WriteLine(una.Agregar(3))
        Console.WriteLine(una.Agregar(2))
        Console.WriteLine(una.Agregar(0))
        Console.WriteLine(una.Saldo)
        Dim otra As New Caja()
        Console.WriteLine(otra.Saldo)
    End Sub
End Module
~~~

True, False, True, False, saldo 5, otra 0. Cambia la tercera solicitud a 1: saldo final 4. Si se suma antes de comprobar, una solicitud rechazada puede dejar la caja alterada: verifica estado tras cada operación, no solo saldo final.

</details>

## Cuándo utilizarlo

Para modelos pequeños de negocio; antes de integrar una interfaz o persistencia, comprueba la regla del objeto. No escribas sobre archivos existentes; no se afirma seguridad de concurrencia.

## Tres retos independientes

Resuelve cada reto en una copia de práctica nueva. Anota predicción, entregable, casos, resultado observado o razonado y ayuda. No consultes la solución primero. Si falta entorno entrega la traza y registra ejecución pendiente.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Caja capacidad 7, inicio 0; agrega 3,5,4,-1. | Cada Boolean y estado; rechazo conserva saldo; capacidad exacta válida. |
| Intermedia | Caja capacidad 6, solicita 2,5,4. Genera reporte textual con saldo final y número de aceptaciones. En carpeta de práctica nueva, destino reporte.txt ausente; después vuelve a intentar con archivo existente de contenido RESERVADO. | Informe reproducible sin sustituir RESERVADO; demuestra ambos estados del destino. |
| Difícil | Dos cajas independientes capacidad 8, A con solicitudes 3,0,6,5, B con 2,7. Define función de prueba y traza estado y Boolean para cada movimiento. Un programa alteró estado ante rechazo. | Pruebas con estados antes y después, independencia, rechazo de cero y exceso, igualdad. Aísla el defecto, corrige y repite; añade reporte textual de los dos estados. |

[Pistas progresivas](../practicas/18-pistas.md) · [Rectifica tu solución](../practicas/18-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Capacidad 3, pide 2,2,1.
- **7 días:** Dos objetos capacidad 4: A 4,1; B 2,0.
- **30 días:** Reporte existente con texto NO TOCAR; saldo 5 y tres aceptaciones; elige cómo protegerlo y prueba destino nuevo.

[Rectificación de los repasos, después de intentarlos](../practicas/18-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno por separado.

## Cierre del recorrido

Resuelve la [evaluación final](../practicas/EVALUACIONES-ACUMULATIVAS.md#evaluacion-final) sin mirar la rectificación: demuestra los criterios esenciales y registra tu procedimiento, pruebas y límites. Ayuda: capítulos previos, pistas después del intento. Usa la [rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md), con 80 orientativo y todos los esenciales. Si falta evidencia, vuelve al capítulo de refuerzo indicado en la evaluación. Consulta la [rectificación](../practicas/EVALUACIONES-RECTIFICACION.md#evaluacion-final) después del intento y repite la recuperación. La ruta editorial termina; el aprendizaje y mantenimiento continúan. No certifica nivel profesional.

**Comprobación:** revisión documental y contrapruebas del modelo de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes: [Propiedades](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/property-statement) · [File.Exists](https://learn.microsoft.com/en-us/dotnet/api/system.io.file.exists) · [WriteAllText](https://learn.microsoft.com/en-us/dotnet/api/system.io.file.writealltext).

[← Capítulo 17](17-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Portada](../README.md)
