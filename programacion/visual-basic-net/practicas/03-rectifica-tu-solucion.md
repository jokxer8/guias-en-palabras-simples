# 03 · Rectifica tu solución

[← Capítulo](../capitulos/03-opera-y-convierte-valores.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Dentro de Main:

~~~vb
Dim unidades As Integer = 17
Dim capacidad As Integer = 5
Console.WriteLine(unidades \ capacidad)
Console.WriteLine(unidades Mod capacidad)
Console.WriteLine(CDec(5 + 6) / CDec(2))
~~~
Esperas 3 paquetes, 2 sobrantes y 5.5 (el separador decimal puede depender de configuración).

**Si tu intento falla:** Si usas / para cajas, obtienes 3.4, no tres cajas completas.
</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Dentro de Main declara `Dim sobres As Integer = 26`, `Dim porPaquete As Integer = 4`, `Dim paquetes As Integer = sobres \ porPaquete`, `Dim residuo As Integer = sobres Mod porPaquete` y `Dim media As Decimal = CDec(sobres) / CDec(2)`. Muestra las tres variables con WriteLine. Espera 6 paquetes, 2 sobres y 13 de promedio; con 28, espera 7, 0 y 14. La igualdad 6 × 4 + 2 demuestra que no se perdió ningún sobre.

**Si tu intento falla:** Promedio entre dos estantes requiere definir que se reparte total entre dos; no usar división entera en media.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Dentro de Main:

~~~vb
Dim a As Integer = 18
Dim b As Integer = 21
Dim capacidad As Integer = 4
Console.WriteLine(a \ capacidad)
Console.WriteLine(a Mod capacidad)
Console.WriteLine(b \ capacidad)
Console.WriteLine(b Mod capacidad)
Console.WriteLine(CDec(a+b) / CDec(2))
~~~
4,2,5,1,19.5. Reconstruye 4×4+2=18 y 5×4+1=21. Con / en las cajas obtendrías fracciones; solo el promedio necesita decimales.

**Diagnóstico orientativo:** Aparecen 4.25 paquetes completos: revisa operador entero `\` y `Mod`, evita redondear arbitrariamente.

**Si tu intento falla:** No mezcles residuo y promedio: 18/4 son 4 completos y 2 sobrantes.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Divide 22 unidades en grupos de 5 y calcula promedio de 7 y 8. Conserva tu predicción y registra qué ocurrió.
