# 11 · Errores y depuración

[← Capítulo 10](10-archivos-compresion-y-using.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 12 · Acceso seguro a datos](12-acceso-seguro-a-datos.md)

**Meta:** Distinguir un error de formato de un valor válido y localizar la línea que falla.

## Antes de empezar

Un registro de préstamo recibe texto en lugar de cantidad. Algunas equivocaciones impiden compilar, otras surgen al ejecutar y otras producen un resultado incorrecto sin avisar. Una excepción es el aviso de ejecución que interrumpe las instrucciones normales; no se debe ocultar.

**Requisitos y preparación:** [02: tipos](02-guarda-datos-y-protege-sus-tipos.md), [03: conversión](03-opera-y-convierte-valores.md), [04: decisiones](04-decisiones-y-cortocircuito.md). Proyecto de consola 01; usa datos literales ficticios. En papel, sigue cada línea y marca ejecución pendiente.

## Las piezas que vas a usar

- Integer.Parse convierte texto numérico en entero; si la forma no es válida, provoca FormatException. Un número que supera el rango causa OverflowException. No todos los errores son del mismo tipo.
- Try delimita instrucciones que pueden fallar; Catch con el tipo concreto indica la reacción adecuada; Finally se ejecuta al abandonar el bloque incluso si falla. End Try cierra. No uses Catch vacío ni continúes con cero inventado.
- ex As FormatException nombra un objeto de error; ex.Message describe el fallo, pero el texto concreto depende del idioma. No copies rutas o datos sensibles en registros.
- CLng convierte Integer a Long (64 bits) antes de multiplicar; conserva los valores de este ejemplo sin desbordar un Integer.
- Un punto de interrupción del depurador pausa antes de una línea. En Visual Studio, con un proyecto ya abierto, clic en el margen de la línea Parse, F5, F10 para avanzar una instrucción, inspecciona texto en variables locales. Sin IDE, usa predicción y Console.WriteLine antes y después. Distingue el valor de prueba de un diagnóstico.

## Del problema al ejemplo

**Predice primero:** Qué líneas se ejecutan con "3", "x" y "2147483648"? En cuál aparecerá el doble, y en cuál no debe aparecer?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Texto de entrada → Convertir y decidir → Resultado o aviso](../assets/mapa-11.svg)

En Program.vb del proyecto ficticio escribe y ejecuta; cambia únicamente el literal de texto para cada prueba.

~~~vb
Option Strict On
Imports System
Module Program
    Sub Main()
        Dim texto As String = "3"
        Try
            Dim cantidad As Integer = Integer.Parse(texto)
            Console.WriteLine(CLng(cantidad) * 2)
        Catch ex As FormatException
            Console.WriteLine("Formato incorrecto")
        Catch ex As OverflowException
            Console.WriteLine("Fuera de rango")
        Finally
            Console.WriteLine("Fin de intento")
        End Try
    End Sub
End Module
~~~
CLng ensancha a Long antes de duplicar, para no desbordar el Integer ya convertido.

3 produce 6 y Fin de intento; x produce Formato incorrecto y Fin de intento; 2147483648 produce Fuera de rango y Fin de intento. Antes de modificar, detén en Parse y comprueba texto. Cambia a "-2": produce -4; no es error de formato, pero podría infringir una regla de cantidad positiva. Si el programa muestra cero ante x, localiza qué línea asigna un número por defecto y elimínala de la rama de error.

</details>

## Cuándo utilizarlo

Usa validación explícita o TryParse para entrada esperada incorrecta; maneja excepciones concretas donde sabes qué hacer. Si no puedes recuperar, informa y no simules éxito.

## Tres retos independientes

Resuelve con casos ficticios en una copia propia nueva. Anota predicción, procedimiento, resultado observado o razonado, pruebas y explicación de tu decisión. No consultes las claves antes de intentar, ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Conversión de cajas: texto "8", "ocho", "2147483648"; muestra triple solo cuando se convierte. | Clasifica las tres salidas y verifica mensaje final en todos. |
| Intermedia | Préstamos: convierte "-1","0","4","tres"; acepta solo enteros positivos y muestra cantidad. | No confundas formato con regla; entrega traza de cada caso. |
| Difícil | Un programa siempre muestra "Fin" y además informa total 0 ante "nada". Construye una versión propia con regla cantidad 1–5, precio 7; prueba "nada","0","1","3","5","6","2147483648". | Identifica error mediante las trazas, no reportes total fuera de rango, prueba reparación. |

[Pistas progresivas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Clasifica "5" y "cinco" y predice si Finally corre.
- **7 días:** Regla 2–6, precio 4; prueba "1","2","5","6","7","x".
- **30 días:** Un contador registra cero incorrecto cuando recibe "S". Define regla que permite cero, rechaza negativos y diferencia error de formato; prueba "0","-1","S","2".

[Rectificación de los repasos, después de intentarlos](../practicas/11-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra el entorno y ayuda por separado.

El tramo 09–12 sigue abierto. La recuperación acumulativa comienza al completar su evaluación; practica ahora solo conceptos disponibles.

**Comprobación:** revisión documental y contrapruebas de diseño, no ejecución en el SDK de VB.NET. Sin observación con estudiantes. Fuentes oficiales consultadas el 29/12/2026: [Try...Catch...Finally](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/try-catch-finally-statement) · [Integer.Parse](https://learn.microsoft.com/en-us/dotnet/api/system.int32.parse).

[← Capítulo 10](10-archivos-compresion-y-using.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 12 · Acceso seguro a datos](12-acceso-seguro-a-datos.md)
