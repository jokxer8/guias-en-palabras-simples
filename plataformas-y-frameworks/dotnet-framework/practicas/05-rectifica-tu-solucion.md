# 05 · Rectifica tu solución

[Capítulo](../capitulos/05-entiende-memoria-gc-y-jit.md) · [Pistas](05-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Alias</summary>

Ambas ven dos elementos en una misma lista. Si construyes new List independiente, recuentos difieren; distingue copia.

</details>

<details>
<summary>Intermedia · Null</summary>

Segunda tiene Rojo, Azul (2). Si también se pierde acceso, puede ser elegible para GC; no asegures momento de recolección.

</details>

<details>
<summary>Difícil · Dos listas</summary>

Alias 2, B 1. A=null no fuerza GC; aún hay alias. JIT traduce IL cuando corresponde, no administra referencias por sí solo.

</details>

<details>
<summary>Implementación orientativa del reto intermedio</summary>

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

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
