# 15 · Pruebas, mantenimiento y extensiones

[← Capítulo 14](14-hilos-tareas-y-progreso.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente:** [16 · Prácticas fáciles](16-practicas-faciles.md)

**Meta:** Comprobar una regla de descuento y distinguir una prueba de su ejecución real.

## Antes de empezar

Una cooperativa modifica su calculadora de precios. Antes de cambiar la implementación conviene guardar los ejemplos que definen la regla. Una prueba de regresión comprueba que una modificación no rompa comportamiento anterior. El caso interior y el límite deben distinguir una comparación estricta de una inclusiva.

**Preparación:** Usa un proyecto de consola VB.NET de práctica como en [01](01-crea-tu-primer-programa.md). Sustituye Program.vb en un proyecto desechable propio. Puedes trazar resultados en papel si no hay entorno.

## Las piezas que vas a usar

- Una prueba unitaria contrasta una función aislada con un resultado esperado; una de integración comprueba componentes juntos. Una prueba manual de consola no necesita un marco de pruebas adicional.
- Reutiliza Function, ByVal y Return del [07](07-funciones-byval-byref-y-recursion.md), If del [04](04-decisiones-y-cortocircuito.md) y tipos del [02](02-guarda-datos-y-protege-sus-tipos.md). >= incluye igualdad; <> compara desigualdad. Pasar un dato y un esperado separados por coma permite verificar cada caso.
- La reflexión consulta metadatos de tipos y miembros durante la ejecución. Una extensión añade sintaxis de llamada a un tipo existente mediante un método de módulo marcado con atributo Extension; no modifica el tipo original. Son panorama opcional, no requisitos de esta práctica. Una función clara y pruebas pequeñas suelen ser mejores que inspección dinámica para una regla simple.

## Del problema al ejemplo

**Predice primero:** Si un descuento de 5 se aplica desde 20 unidades, compara 19, 20 y 21. Qué caso detecta cambiar >= por >?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Prueba 1, 2, 4, 6, 7 → Incluye límites → Detecta el mutante](../assets/mapa-15.svg)

~~~vb
Option Strict On
Module Program
    Function Descuento(ByVal unidades As Integer) As Integer
        If unidades >= 20 Then
            Return 5
        End If
        Return 0
    End Function
    Sub Comprobar(ByVal unidades As Integer, ByVal esperado As Integer)
        If Descuento(unidades) = esperado Then
            Console.WriteLine("OK")
        Else
            Console.WriteLine("Fallo")
        End If
    End Sub
    Sub Main()
        Comprobar(19, 0)
        Comprobar(20, 5)
        Comprobar(21, 5)
    End Sub
End Module
~~~

Tres OK. Sustituye >= por >: el resultado central pasa a Fallo, los demás conservan OK. Restablece el operador y comprueba tres OK. Si solo pruebas una cantidad muy grande, el error puede quedar oculto. Mantén los esperados independientes de la función; nunca los computes invocándola.

</details>

## Cuándo utilizarlo

Usa pruebas al cambiar reglas, recolecta entradas y resultados; para interfaces y bases añade verificación de integración. No confundas ausencia de error con una prueba satisfactoria.

## Tres retos independientes

Anota predicción, procedimiento, resultados, ayuda recibida y razón de tu decisión. Conserva el proyecto o la traza. No consultes la solución antes del intento ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Envíos: tarifa 4 hasta peso 3 incluido; por encima, 7. Prueba 2,3,4. | Función y traza de tres casos; detecta una variante que use < en lugar de <=. |
| Intermedia | Una biblioteca rechaza préstamos de 0 o negativos; acepta hasta 4 inclusive. Prueba -1,0,1,3,4,5. | Tabla Boolean y regla propia; incluye límites y un interior. |
| Difícil | Un sistema suma puntos: por visita 2, salvo desde 5 visitas inclusive, donde añade un bono único de 3. Datos 0,4,5,6. Una versión multiplica el bono por visitas. | Predice cuatro totales, contrasta variante y decide si reflexión/extensión son indispensables. |

[Pistas progresivas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Tarifa desde 8: 7,8,9; regla 2 hasta 8 incluido, 6 después.
- **7 días:** Préstamo de 1 a 3: -1,0,2,3,4; usa Boolean.
- **30 días:** Bono de 5 desde 4 visitas; base 3 por visita; datos 0,3,4,9, contrasta >= y >.

[Rectificación de los repasos, después de intentarlos](../practicas/15-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno por separado.

**Cierre del módulo 4 (13–15).** Resuelve la [evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4) con la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md), 80/100 orientativo y criterios esenciales. Si no explicas cada decisión, refuerza desde [13](13-windows-forms-y-wpf.md). Consulta [rectificación](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-4) solo después del intento y continúa a [16](16-practicas-faciles.md).

**Comprobación:** revisión documental y contrapruebas de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes oficiales: [Referencia 1](https://learn.microsoft.com/en-us/dotnet/core/testing/) · [Referencia 2](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/procedures/extension-methods).

[← Capítulo 14](14-hilos-tareas-y-progreso.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente:** [16 · Prácticas fáciles](16-practicas-faciles.md)
