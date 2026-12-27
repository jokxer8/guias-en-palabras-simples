# Rectifica tu solución · 06

[Volver al capítulo](../capitulos/06-trabaja-con-listas-y-diccionarios.md)


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

`var nombres = new List<string>{"Ana","Luis"}; var horas = new Dictionary<string,int>{["Ana"]=0}; foreach(var n in nombres) { if(horas.TryGetValue(n,out int h)) Console.WriteLine($"{n}: {h}"); else Console.WriteLine($"{n}: sin registro"); }`. Ana:0, Luis:sin registro. Si ambos aparecen 0, estás ignorando el booleano. Repite con Luis=4.

### Intermedio

Usa el mismo recorrido con lista C,A,B y diccionario A=8,C=2. Salida C:2, A:8, B:sin registro. Si ves A antes que C, estás recorriendo el diccionario en lugar de la lista. Variante B agregado con 0.

### Difícil

Usa lista A1,A2,A3 y diccionario A1=0,A2=9. Antes: 0,9,ausente. Ejecuta `nombres.Add("A4"); horas["A4"]=7;` y repite el recorrido. Las tres primeras filas no cambian y aparece A4:7. Agregar solo la clave impide que aparezca dentro del foreach de nombres. Variante agrega A3 con 0 y comprueba que ya no es ausente.

[Regresa al enunciado](../capitulos/06-trabaja-con-listas-y-diccionarios.md).
