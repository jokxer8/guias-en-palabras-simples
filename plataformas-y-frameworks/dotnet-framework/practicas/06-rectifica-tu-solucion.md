# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-lee-archivos-rutas-y-zip.md) · [Pistas](06-pistas.md)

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
