# 16 · Prácticas fáciles

[← Capítulo 15](15-pruebas-mantenimiento-y-extensiones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 17 · Prácticas intermedias](17-practicas-intermedias.md)

**Meta:** Resolver texto, números y condiciones básicas con decisiones propias.

## Antes de empezar

Una pequeña feria necesita etiquetas y precios para sus puestos. Esta jornada recupera capítulos 01–04 sin introducir un marco de pruebas. Cada reto comienza con una situación nueva; no uses código de la clave antes de decidir.

**Preparación:** Usa un proyecto de consola VB.NET de práctica como en [01](01-crea-tu-primer-programa.md). Sustituye Program.vb en un proyecto desechable propio. Puedes trazar resultados en papel si no hay entorno.

## Las piezas que vas a usar

- En [01](01-crea-tu-primer-programa.md) usaste Console.WriteLine. En [02](02-guarda-datos-y-protege-sus-tipos.md) declaraste tipos; String conserva texto, Integer guarda enteros.
- & concatena texto; * multiplica; + suma valores numéricos. CStr convierte el número a texto de salida. No mezcles texto y números con +.
- En [04](04-decisiones-y-cortocircuito.md), If/Else decide una rama y AndAlso evalúa la segunda condición solo si hace falta. Registra una fila por entrada, no solo la última.

## Del problema al ejemplo

**Predice primero:** Una etiqueta tiene 3 cajas y cada caja contiene 4 unidades. Qué cambia si hay cero cajas?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Cajas y unidades → Calcula o concatena → Contrasta el cero](../assets/mapa-16.svg)

~~~vb
Option Strict On
Module Program
    Sub Main()
        Dim cajas As Integer = 3
        Dim porCaja As Integer = 4
        Console.WriteLine("Unidades: " & CStr(cajas * porCaja))
    End Sub
End Module
~~~

Imprime Unidades: 12; con cajas = 0 imprime Unidades: 0. El cero es un resultado válido. Un + daría 7 en vez de 12. Devuelve el archivo a sus datos originales antes de intentar los retos.

</details>

## Cuándo utilizarlo

Usa estas tareas para recuperar bases. No necesitas clases, archivos, bases de datos ni interfaz; si aún falla una decisión, vuelve a los capítulos 02–04.

## Tres retos independientes

Anota predicción, procedimiento, resultados, ayuda recibida y razón de tu decisión. Conserva el proyecto o la traza. No consultes la solución antes del intento ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Etiqueta: nombre "Marta", puesto "B2". También "Leo", "A9". Formato nombre + ": " + puesto. | Dos salidas exactas, con separadores y orden. |
| Intermedia | Precio de entrada 6 por persona y 2 de cargo fijo por grupo. Grupos 0,1,4; para cero no se cobra cargo. | Calcula tres totales; justifica la rama para cero. |
| Difícil | Admisión: edad entre 12 y 17 inclusive; datos 11,12,15,17,18. Etiqueta "Admitido" o "No admitido". | Cinco decisiones; no omitas un límite ni aceptes solo extremos. |

[Pistas progresivas](../practicas/16-pistas.md) · [Rectifica tu solución](../practicas/16-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Nombre "Sol", puesto "G7"; mismo formato.
- **7 días:** Grupo 0,2,3; coste 7 y cargo fijo 1 para positivos.
- **30 días:** Acceso de 10 a 12 inclusive; 9,10,11,12,13; diagnostica OrElse.

[Rectificación de los repasos, después de intentarlos](../practicas/16-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno por separado.

**Comprobación:** revisión documental y contrapruebas de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes oficiales: [Referencia 1](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/operators-and-expressions/) · [Referencia 2](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/if-then-else-statement).

[← Capítulo 15](15-pruebas-mantenimiento-y-extensiones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 17 · Prácticas intermedias](17-practicas-intermedias.md)
