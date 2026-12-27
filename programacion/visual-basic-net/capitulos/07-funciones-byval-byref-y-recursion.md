# 07 · Funciones, ByVal, ByRef y recursión

[← Capítulo 06](06-bucles-y-diccionarios.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Distinguir una función que devuelve un resultado de un procedimiento que modifica una variable, y prever cómo termina una llamada recursiva.


### Antes de continuar

**Requisitos:** Proyecto de consola Visual Basic .NET de práctica con SDK .NET y `Option Strict On`, en el entorno explicado en el capítulo 01; no exige Framework clásico. Si solo puedes leer, registra predicciones y deja ejecución pendiente.

**Recupera sin mirar:** Recuerda funciones, parámetros y acumuladores. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Función retorna, Sub ejecuta; ByRef modifica variable llamadora, caso base corta recursión.

## Antes de escribir

En un taller hay cuatro cajas por revisar. Necesitamos calcular cuántas piezas hay si cada caja contiene tres, registrar una caja revisada y contar todas las cajas pendientes. En vez de mezclar los tres trabajos, los separamos en procedimientos con nombres claros.

### Las piezas que vas a usar

- `Function Total(ByVal cajas As Integer, ByVal piezas As Integer) As Integer` declara una función que recibe dos parámetros enteros (cajas y piezas) y devuelve un entero, indicado por el último As Integer. Los paréntesis reúnen los parámetros y la coma los separa. Los argumentos son los valores que entregamos al llamar: Total(4, 3).
- `Return` devuelve el valor y sale de la función; End Function cierra su definición. Sub realiza una tarea sin devolver un valor; End Sub lo cierra.
- `ByVal` pasa una copia del valor de un Integer; cambiar ese parámetro no cambia la variable original. Con objetos (que veremos después), la copia puede apuntar al mismo objeto, por tanto no asegura que su contenido permanezca igual.
- `ByRef` recibe una referencia a la variable que entrega quien llama. Si reasignamos ese parámetro, cambia esa variable original. Úsalo solo cuando el cambio sea intencional.
- Una función recursiva se llama a sí misma. Necesita un caso base para terminar (aquí cajas = 0) y un paso que acerque al caso base (restar uno). El operador * multiplica; + suma; - resta. <= significa menor o igual. Trabajaremos solo con cantidades pequeñas no negativas; evita entradas grandes porque cada llamada ocupa espacio en memoria.

### ¿Por qué?

Un nombre expresa qué hace cada tarea y facilita comprobarla aislada. La diferencia entre ByVal y ByRef permite detectar cambios inesperados.

### ¿Para qué?

Para cálculos reutilizables y para cambios explícitos de una variable, como registrar una caja revisada.

## Del ejemplo a una hipótesis

**Predice primero:** Predice si cambiará una variable entera al pasarla por valor frente a por referencia. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


Sustituye Program.vb en tu proyecto de consola. Predice el valor de cajas después de cada llamada: Total recibe una copia; RevisarUna modifica la variable.

~~~vb
Option Strict On
Option Explicit On
Option Infer On

Module Program
    Function Total(ByVal cajas As Integer, ByVal piezas As Integer) As Integer
        Return cajas * piezas
    End Function

    Sub RevisarUna(ByRef pendientes As Integer)
        If pendientes > 0 Then
            pendientes = pendientes - 1
        End If
    End Sub

    Function Contar(ByVal cajas As Integer) As Integer
        If cajas <= 0 Then
            Return 0
        End If
        Return 1 + Contar(cajas - 1)
    End Function

    Sub Main()
        Dim cajas As Integer = 4
        System.Console.WriteLine("Piezas: " & CStr(Total(cajas, 3)))
        System.Console.WriteLine("Antes: " & CStr(cajas))
        RevisarUna(cajas)
        System.Console.WriteLine("Pendientes: " & CStr(cajas))
        System.Console.WriteLine("Conteo: " & CStr(Contar(cajas)))
    End Sub
End Module
~~~

Guarda y ejecuta `dotnet run`. Espera Piezas: 12, Antes: 4, Pendientes: 3, Conteo: 3. Contar(3) devuelve 1 + Contar(2), después 1 + Contar(1), después 1 + Contar(0); al devolver cero, se reconstruye el total. Cambia cajas a 0: los cuatro resultados son cero. Si quitas el caso base, la llamada recursiva puede consumir toda la pila; no ejecutes ese cambio. Si falta End Function, el compilador señala un bloque incompleto. 


![Total: valor recibido → resultado → RevisarUna: cambia los pendientes → Contar: llamada menor hasta cero](../assets/mapa-07.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Usa Function cuando necesitas un resultado; ByVal como opción habitual para enteros. ByRef solo si la variable original debe cambiar. Para contar cantidades simples, un bucle suele ser más práctico; aquí la recursión ayuda a entender problemas que se dividen en partes menores.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Escribe función minutos(dias,diario) y prueba (3,10),(0,8).

**Aceptación:** Entrega función con dos parámetros y retorno; prueba una duración normal y cero.

#### 2 · Intermedia — transferencia

Simula sobres de invitaciones: hay cinco sobres y dos tarjetas por sobre. Escribe una función para calcular tarjetas, un Sub que reduce los sobres pendientes en uno sin permitir negativos y una función recursiva que suma cantidades pequeñas desde el valor recibido hasta cero. Predice tarjetas totales, sobres pendientes y suma de los pendientes después de Entregar, antes de ejecutar. Comprueba también cero.

**Aceptación:** Registra tarjetas totales y sobres después de llamada, y suma recursiva; incluye prueba cero que termina.

#### 3 · Difícil — creación y diagnóstico

Define descuento de un pendiente por ByRef sin bajar de cero y una función recursiva sumaHasta para 4 y 0; compara con ByVal para una copia.

**Incidencia sin causa revelada:** La recursión no termina para 0. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Comprueba límites de decremento, efecto de ByRef frente a ByVal y dos entradas recursivas, explicando el caso base.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba comprueba ByRef/ByVal y caso base. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Define minutos(4,8) y (0,6), comprueba retorno.
- En 7 días: Con tres sobres de cuatro tarjetas, calcula total, reduce pendiente en uno y suma pendientes hasta cero; prueba cero.
- En 30 días: Desde contador 6, reduce por referencia pero no bajo cero, compara ByVal; calcula suma recursiva de 3 y 0.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

- [Pistas](../practicas/07-pistas.md)
- [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [ByVal y ByRef](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/procedures/differences-between-passing-an-argument-by-value-and-by-reference) · [Recursión](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/procedures/recursive-procedures) · [Índice](https://goalkicker.com/VisualBasic_NETBook/). Se consultó el índice de GoalKicker como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 06](06-bucles-y-diccionarios.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 08](08-clases-y-encapsulacion.md) después de intentar las prácticas.
