# 03 · Opera y convierte valores

[← Capítulo 02](02-guarda-datos-y-protege-sus-tipos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Distinguir una división con fracciones de un reparto de unidades enteras y elegir una conversión explícita.


### Antes de continuar

**Requisitos:** Proyecto de consola Visual Basic .NET de práctica con SDK .NET y `Option Strict On`, en el entorno explicado en el capítulo 01; no exige Framework clásico. Si solo puedes leer, registra predicciones y deja ejecución pendiente.

**Recupera sin mirar:** Recuerda Integer, inferencia y resultado calculado. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** `\` cociente entero, `Mod` residuo; `/` división no entera.

## Antes de escribir

Una biblioteca dispone de 17 separadores y quiere repartirlos en paquetes de 3. Hay dos preguntas distintas: cuántos paquetes completos se forman y cuánto correspondería a cada grupo si el reparto pudiera tener fracciones. Ahora aprenderás a elegir la operación y el tipo que responden a cada pregunta.

### Las piezas que vas a usar

- Conserva las tres opciones, el módulo Program, Main y WriteLine del capítulo anterior. Las variables son nombres; Dim declara, As introduce un tipo y = asigna. Los puntos separan miembros y los paréntesis rodean argumentos.
- `+` suma, `-` resta, `*` multiplica. La división `/` devuelve un cociente que puede tener fracciones; con operandos Integer devuelve Double. No es igual a `\` (barra invertida), que calcula el cociente entero; aquí usamos operandos enteros positivos.
- `Mod` calcula el residuo de dividir dos enteros. En nuestro caso 17 es 5 veces 3, más 2. No confundas un residuo con un porcentaje.
- `Decimal` es un tipo que representa muchos valores decimales de forma exacta, útil en cantidades monetarias; no representa todas las fracciones exactamente. `CDec(piezas)` convierte expresamente el entero en Decimal; al dividir dos Decimal el resultado conserva ese tipo. En este ejemplo dividimos 17 entre 2 para obtener 8,5 exacto.
- `CInt` convierte a Integer: si recibe una fracción, redondea al entero más próximo (en caso de empate, al entero par). No lo uses como sustituto de la división entera. `CStr` convierte un valor a texto; `&` concatena dos textos si quieres mostrar una frase. Las comillas rodean texto literal.
- Option Strict On no permite guardar implícitamente un Double en un Integer. Mantén esa protección; si necesitas convertir, decide conscientemente si es correcto perder la parte fraccionaria.

### ¿Por qué?

Una cuenta correcta puede producir una respuesta inapropiada si elegimos el tipo o la operación equivocados.

### ¿Para qué?

Para diferenciar paquetes completos y sobrantes de un promedio, sin confundir números y texto.

## Del ejemplo a una hipótesis

**Predice primero:** Hay 17 unidades en paquetes de 3; predice paquetes completos y resto. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


Abre el proyecto Saludo del capítulo 01 y reemplaza Program.vb. Primero calcula el número de paquetes y las piezas sobrantes. Luego calcula la cantidad media de piezas si dividieras entre dos grupos usando Decimal. Verifica mentalmente que el cociente y el residuo reconstruyen 17.

~~~vb
Option Strict On
Option Explicit On
Option Infer On

Module Program
    Sub Main()
        Dim piezas As Integer = 17
        Dim capacidad As Integer = 3
        Dim completos As Integer = piezas \ capacidad
        Dim sobra As Integer = piezas Mod capacidad
        Dim promedio As Decimal = CDec(piezas) / CDec(2)
        System.Console.WriteLine("Paquetes completos: " & CStr(completos))
        System.Console.WriteLine("Sobrantes: " & CStr(sobra))
        System.Console.WriteLine("Promedio: " & CStr(promedio))
    End Sub
End Module
~~~

Guarda y ejecuta `dotnet run` en la carpeta Saludo. Espera 5 completos, 2 sobrantes, y promedio 8,5 (o 8.5, según la configuración regional). Cambia piezas a 18; antes de ejecutar, calcula el reparto y el promedio.

Para reconocer el error de tipo, cambia únicamente la expresión del cociente entero a `piezas / capacidad`. Option Strict On impide la conversión implícita de Double a Integer. Vuelve a usar la barra invertida y confirma. Si cambias capacidad a cero obtendrías una división por cero en el reparto entero; no lo uses como dato real. En el próximo capítulo aprenderás a proteger esa operación.


![17 piezas → división entera → cinco paquetes y dos sobrantes → división decimal](../assets/mapa-03.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Usa reparto entero y Mod para agrupar objetos que no pueden dividirse. Usa Decimal cuando la regla admite decimales y un tipo exacto sea conveniente. Las conversiones que redondean requieren una decisión explícita.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Divide 17 unidades en paquetes de 5: cociente entero y residuo; calcula promedio de 5 y 6.

**Aceptación:** Entrega cociente entero, residuo y promedio decimal con operadores adecuados y explica qué representa cada uno.

#### 2 · Intermedia — transferencia

Una tienda prepara 26 sobres en paquetes de 4 y quiere repartir todos los sobres entre dos estantes: calcula promedio por estante (total dividido entre 2), además de paquetes completos y sobrantes. Escribe variables, cociente entero, residuo y promedio decimal. Predice los tres resultados. Haz una segunda prueba con 28 sobres. No copies la frase de salida: redacta una propia y explica qué dato es un promedio y qué dato no puede tener fracciones.

**Aceptación:** Coteja cálculos para 26 y 28 sobres y verifica que cociente y residuo reconstruyen la cantidad.

#### 3 · Difícil — creación y diagnóstico

Compara 18 y 21 sobres en cajas de 4; informa paquetes completos y sobrantes; usa una salida decimal para promedio de ambos.

**Incidencia sin causa revelada:** Aparecen 4.25 paquetes completos. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Comprueba los dos repartos y promedio, conservando la distinción de división entera y decimal; explica el síntoma de paquetes fraccionarios.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba reconstruye unidades con cociente y residuo, promedio decimal. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Divide 22 unidades en grupos de 5 y calcula promedio de 7 y 8.
- En 7 días: Con 33 y 36 sobres de 5, verifica cociente, residuo y promedio por dos estantes.
- En 30 días: Compara repartos de 14 y 21 en cajas de 3 y calcula promedio decimal entre cantidades; prueba que no haya paquetes fraccionarios.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

- [Pistas](../practicas/03-pistas.md)
- [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en el entorno indicado pendiente. Los resultados mostrados son esperados, no mediciones.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Operadores aritméticos](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/operators/arithmetic-operators) · [Conversiones](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/functions/type-conversion-functions). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 02](02-guarda-datos-y-protege-sus-tipos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 04](04-decisiones-y-cortocircuito.md) después de intentar las prácticas.
