# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-entiende-memoria-gc-y-jit.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Ambas referencias al mismo objeto observan 2; no hay copia.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~csharp
var colores = new List<string> { "Rojo" };
var copia = colores;
colores = null;
copia.Add("Azul");
Console.WriteLine(copia.Count);
~~~

Resultado esperado: 2. Se asignó una referencia, no otra lista. Si ninguna referencia alcanzable conserva la lista, será candidata a recolección; el instante depende del CLR. El bloque se escribe dentro de Main de un proyecto de consola .NET Framework 4.8, con System y System.Collections.Generic.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Primera (por alias) aumenta, segunda no cambia; null en una variable no destruye objeto alcanzable.

**Diagnóstico orientativo:** Se afirma que null libera memoria inmediatamente: distingue alcanzabilidad y momento no garantizado de GC.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
