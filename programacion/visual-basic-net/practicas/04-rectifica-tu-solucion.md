# 04 · Rectifica tu solución

[← Capítulo](../capitulos/04-decisiones-y-cortocircuito.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Dentro de Main, prueba `cantidad` con 0,3,5:

~~~vb
Dim cantidad As Integer = 3
If cantidad >= 3 Then
    Console.WriteLine("Alcanza")
Else
    Console.WriteLine("No alcanza")
End If
~~~
No alcanza para 0; alcanza para 3 y 5. El operador incluye la igualdad.

**Si tu intento falla:** Con > excluirías cantidad 3 del mínimo 3.
</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Dentro de Main declara tornillos y capacidad como Integer. Usa `If tornillos < 0 OrElse capacidad <= 0 Then` y muestra «Entrada inválida»; sigue con `ElseIf capacidad > 0 AndAlso (tornillos \ capacidad) >= 1 Then` y muestra «Caja disponible»; usa Else para «Faltan tornillos» y cierra con End If. Para (12, 6), (5, 6) y (12, 0) espera respectivamente disponible, faltan e inválida. No se divide cuando la capacidad es cero.

**Si tu intento falla:** No dividas para decidir si entrada es inválida: revisa capacidad primero.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Dentro de Main modifica datos de cada prueba (12,3),(2,3),(12,0),(-1,3):

~~~vb
Dim personas As Integer = 12
Dim tamano As Integer = 3
If personas < 0 OrElse tamano <= 0 Then
    Console.WriteLine("Entrada invalida")
ElseIf tamano > 0 AndAlso (personas \ tamano) >= 1 Then
    Console.WriteLine(personas \ tamano)
Else
    Console.WriteLine("Insuficiente")
End If
~~~
4, Insuficiente, Entrada invalida, Entrada invalida. La validación precede a toda división; AndAlso también protege la segunda parte si tamaño no es positivo. Prueba tamaño 0 sin depender de un error para comunicar el rechazo.

**Diagnóstico orientativo:** El cero provoca excepción antes del aviso: revisa orden y operador de cortocircuito.

**Si tu intento falla:** Cambiar AndAlso por And puede evaluar división aun con tamaño 0; impide acceso con guardia previa.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Clasifica 3,4,5 para capacidad mínima 4. Conserva tu predicción y registra qué ocurrió.
