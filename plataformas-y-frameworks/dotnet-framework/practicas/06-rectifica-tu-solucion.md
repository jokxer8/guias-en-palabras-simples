# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-lee-archivos-rutas-y-zip.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Texto leído Prueba; ruta creada dentro de laboratorio, no máquina ajena.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Antes dos textos iguales y después una discrepancia; original no cambia; carpeta separada evita sobrescribir.

**Diagnóstico orientativo:** ZIP falla porque destino existe o está dentro del origen: revisa rutas, usa destino único, no borres nada automático.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
