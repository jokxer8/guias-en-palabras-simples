# 02 · Guarda datos y protege sus tipos

[← Capítulo 01](01-crea-tu-primer-programa.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 03](03-opera-y-convierte-valores.md)

**Meta:** Representar cantidades con variables y hacer que el compilador avise sobre tipos incompatibles.

## Antes de escribir

Una biblioteca prepara tres paquetes con cinco separadores cada uno. A mano esperamos quince. Si mañana prepara cuatro paquetes, conviene cambiar solamente ese dato. Para ello usaremos variables con nombres y tipos.

### Las piezas que vas a usar

- Una **variable** es un nombre asociado a un dato que nuestro código puede usar y cambiar. `Dim cantidad As Integer = 3` declara la variable `cantidad`: `As` indica el tipo y `Integer` representa números enteros de 32 bits. `=` asigna el valor de la derecha, no compara aquí. Un `String` representa texto; las comillas marcan el literal.
- `Option Explicit On` exige declarar nombres antes de usarlos. `Option Strict On` rechaza, entre otros casos, conversiones implícitas que pueden perder datos y llamadas a miembros cuyos tipos no se conocen al compilar. `Option Infer On` permite deducir el tipo de una variable local a partir del valor inicial, por ejemplo `Dim total = cantidad * precio`. Las opciones se escriben al inicio del archivo, antes de Module.
- En este ejercicio `*` multiplica. En otros cálculos usarás `+` suma, `-` resta y `/` división. El asterisco no es la letra x.
- `System.Console.WriteLine(total)` muestra el valor de la variable (sin comillas). `System.Console.WriteLine("Total de separadores:")` muestra texto. Conservamos el significado de puntos, paréntesis, sangría y cierre de bloques del capítulo 01.

### ¿Por qué?

Un tipo ayuda a diferenciar un dato numérico de un texto; declarar las variables reduce confusiones y errores de nombre.

### ¿Para qué?

Para guardar los datos del problema, calcular un resultado y mostrarlo de manera verificable.

![Cantidad: entero → Tipo declarado → Multiplicación → Total: entero](../assets/mapa-02.svg)

### ¿Cómo?

Abre el proyecto Saludo del capítulo 01 en tu editor. En vez de agregar estas líneas después de End Module, vas a sustituir Program.vb completo. Primero decide qué datos son enteros, luego construye la cuenta y por último muestra el resultado. Los valores iniciales son 3 y 5. El compilador puede deducir que total es Integer porque estamos multiplicando dos Integer.

~~~vb
Option Strict On
Option Explicit On
Option Infer On

Module Program
    Sub Main()
        Dim paquetes As Integer = 3
        Dim separadores As Integer = 5
        Dim total = paquetes * separadores
        System.Console.WriteLine("Total de separadores:")
        System.Console.WriteLine(total)
    End Sub
End Module
~~~

Guarda y ejecuta `dotnet run` en la carpeta Saludo. Debes obtener:

~~~text
Total de separadores:
15
~~~

Predice el resultado antes de cambiar paquetes a 4. Después verifica que el programa dé 20 sin cambiar la multiplicación. Para observar la protección, sustituye temporalmente `3` por `"tres"` en la declaración de paquetes. No es un entero y Option Strict On impide esa conversión implícita. Lee la línea señalada, restaura un número y ejecuta. Prueba también un error de nombre en la línea de salida: con Option Explicit On un nombre no declarado produce un error de compilación. No desactives las opciones para ocultar el problema.

### ¿Cuándo usarlo?

Usa Integer para cantidades pequeñas que no admiten fracciones y String cuando el dato sea texto. Prefiere tipos explícitos cuando ayuden a entender el significado del dato; usa inferencia local cuando el valor haga evidente su tipo.

### Práctica

Crea una variante para contar etiquetas: 6 hojas con 8 etiquetas en cada una. Elige nombres, declara los dos datos y utiliza una variable cuyo tipo se deduzca. Muestra el resultado. Prueba con 0 hojas y explica por qué no cambia la fórmula.

- [Pistas](../practicas/02-pistas.md)
- [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en el entorno indicado pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [Option Strict](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/option-strict-statement) · [Option Explicit](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/option-explicit-statement) · [Option Infer](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/option-infer-statement). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 01](01-crea-tu-primer-programa.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 03](03-opera-y-convierte-valores.md)
