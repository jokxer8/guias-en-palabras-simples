# 06 · Rectifica tu solución

[Capítulo](../capitulos/06-lee-archivos-rutas-y-zip.md) · [Pistas](06-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Lectura</summary>

Se recupera Prueba. Si leyó otro archivo, comprueba ruta absoluta y nombre; no sobrescribas existente.

</details>

<details>
<summary>Intermedia · ZIP</summary>

Inventario Mesa: 2 y notas Revisado coinciden. Cambiar copia a «Pendiente» difiere solo de notas original; verifica origen.

</details>

<details>
<summary>Difícil · Destino</summary>

A y B se recuperan; cambia A extraída y coteja B igual. Si falla por ruta existente, regístrala y usa destino nuevo; no elimines archivo anterior.

</details>

<details>
<summary>Implementación orientativa del reto intermedio</summary>

Dentro de Main, conserva las líneas de creación de raiz y origen del ejemplo. Sustituye la parte de escritura y compresión por:

~~~csharp
string inventario = Path.Combine(origen, "inventario.txt");
string notas = Path.Combine(origen, "notas.txt");
File.WriteAllText(inventario, "Mesa: 2");
File.WriteAllText(notas, "Revisado");
string zip = Path.Combine(raiz, "entrega.zip");
string destino = Path.Combine(raiz, "copia");
ZipFile.CreateFromDirectory(origen, zip);
ZipFile.ExtractToDirectory(zip, destino);
Console.WriteLine(File.ReadAllText(inventario) ==
    File.ReadAllText(Path.Combine(destino, "inventario.txt")));
Console.WriteLine(File.ReadAllText(notas) ==
    File.ReadAllText(Path.Combine(destino, "notas.txt")));
File.WriteAllText(Path.Combine(destino, "notas.txt"), "Pendiente");
Console.WriteLine(File.ReadAllText(notas) ==
    File.ReadAllText(Path.Combine(destino, "notas.txt")));
~~~

Esperamos True, True y False. La comparación de texto verifica contenido lógico, no identidad binaria; la fuente permanece intacta.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
