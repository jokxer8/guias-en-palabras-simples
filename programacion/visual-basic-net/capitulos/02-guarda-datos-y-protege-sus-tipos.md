# 02 · Guarda datos y protege sus tipos

[← Capítulo 01](01-crea-tu-primer-programa.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Representar cantidades con variables y hacer que el compilador avise sobre tipos incompatibles.


### Antes de continuar

**Requisitos:** Proyecto de consola Visual Basic .NET de práctica con SDK .NET y `Option Strict On`, en el entorno explicado en el capítulo 01; no exige Framework clásico. Si solo puedes leer, registra predicciones y deja ejecución pendiente.

**Recupera sin mirar:** Recuerda cómo se muestra un dato y qué distingue un valor de texto. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** `Dim` declara, `As` fija tipo y `=` asigna un valor.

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

## Del ejemplo a una hipótesis

**Predice primero:** Los valores iniciales son 3 y 5. Predice producto y tipo. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


![Cantidad: entero → Tipo declarado → Multiplicación → Total: entero](../assets/mapa-02.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Usa Integer para cantidades pequeñas que no admiten fracciones y String cuando el dato sea texto. Prefiere tipos explícitos cuando ayuden a entender el significado del dato; usa inferencia local cuando el valor haga evidente su tipo.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Declara `Integer` para 3 cajas y 7 piezas; muestra el total sin escribirlo como constante.

**Aceptación:** Declara datos y permite inferir el tipo del total; comprueba su cálculo sin asignar el resultado a mano.

#### 2 · Intermedia — transferencia

Crea una variante para contar etiquetas: 6 hojas con 8 etiquetas en cada una. Elige nombres, declara los dos datos y utiliza una variable cuyo tipo se deduzca. Muestra el resultado. Prueba con 0 hojas y explica por qué no cambia la fórmula.

**Aceptación:** Usa tipos e inferencia para las etiquetas; coteja caso inicial y cero hojas, manteniendo fórmula.

#### 3 · Difícil — creación y diagnóstico

Calcula un pedido de 4 paquetes por 6 y otro de 3 por 2; valida que asignar «cuatro» a Integer sea incompatible con Option Strict On.

**Incidencia sin causa revelada:** El código acepta demasiadas conversiones. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Comprueba ambos subtotales y su total; registra que Option Strict On está activo y la incompatibilidad textual sin forzar la conversión.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba comprueba inferencia y rechazo de texto con Strict On. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Declara 4 cajas de 5, calcula total con tipo inferido.
- En 7 días: Prueba 3 hojas de 9 y 0 hojas; no escribas total fijo.
- En 30 días: Con 3 paquetes de 8 y 2 de 4, totaliza; prueba asignación de "tres" a Integer con Strict On.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

- [Pistas](../practicas/02-pistas.md)
- [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en el entorno indicado pendiente. Los resultados mostrados son esperados, no mediciones.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Option Strict](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/option-strict-statement) · [Option Explicit](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/option-explicit-statement) · [Option Infer](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/option-infer-statement). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 01](01-crea-tu-primer-programa.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 03](03-opera-y-convierte-valores.md) después de intentar las prácticas.
