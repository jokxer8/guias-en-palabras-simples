# 03 · Opera y convierte valores

[← Capítulo 02](02-guarda-datos-y-protege-sus-tipos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 04](04-decisiones-y-cortocircuito.md)

**Meta:** Distinguir una división con fracciones de un reparto de unidades enteras y elegir una conversión explícita.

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

![17 piezas → división entera → cinco paquetes y dos sobrantes → división decimal](../assets/mapa-03.svg)

### ¿Cómo?

Abre el proyecto Saludo del capítulo 01 y reemplaza Program.vb. Primero calcula el número de paquetes y las piezas sobrantes. Luego calcula la cantidad media de piezas si dividieras entre dos grupos usando Decimal. Verifica mentalmente la reconstrucción 5 × 3 + 2 = 17.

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

### ¿Cuándo usarlo?

Usa reparto entero y Mod para agrupar objetos que no pueden dividirse. Usa Decimal cuando la regla admite decimales y un tipo exacto sea conveniente. Las conversiones que redondean requieren una decisión explícita.

### Práctica

Una tienda prepara 26 sobres en paquetes de 4 y quiere saber el promedio entre dos estantes. Escribe variables, cociente entero, residuo y promedio decimal. Predice los tres resultados. Haz una segunda prueba con 28 sobres. No copies la frase de salida: redacta una propia y explica qué dato es un promedio y qué dato no puede tener fracciones.

- [Pistas](../practicas/03-pistas.md)
- [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en el entorno indicado pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [Operadores aritméticos](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/operators/arithmetic-operators) · [Conversiones](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/functions/type-conversion-functions). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 02](02-guarda-datos-y-protege-sus-tipos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 04](04-decisiones-y-cortocircuito.md)
