# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-entiende-memoria-gc-y-jit.md) · [Pistas](05-pistas.md)

~~~csharp
var colores = new List<string> { "Rojo" };
var copia = colores;
colores = null;
copia.Add("Azul");
Console.WriteLine(copia.Count);
~~~

Resultado esperado: 2. Se asignó una referencia, no otra lista. Si ninguna referencia alcanzable conserva la lista, será candidata a recolección; el instante depende del CLR. El bloque se escribe dentro de Main de un proyecto de consola .NET Framework 4.8, con System y System.Collections.Generic.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.
