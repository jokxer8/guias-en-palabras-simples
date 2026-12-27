# Rectifica tu solución · 03

[Volver al capítulo](../capitulos/03-toma-decisiones-y-valida-texto-con-tryparse.md)


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

Pasa cada texto a `int.TryParse(texto, out int cantidad)`; solo si devuelve true comprueba `cantidad < 0`. 7 y 0 se convierten y son no negativos, x no se convierte (no utilices el valor out). Un error común es hacer la comparación incluso cuando TryParse es false; distingue x de 0. Variante -3.

### Intermedio

Dentro de Main usa `string? texto = Console.ReadLine(); if (!int.TryParse(texto,out int n)) Console.WriteLine("Texto inválido"); else if (n < 0 || n > 5) Console.WriteLine("Fuera de rango"); else Console.WriteLine("Préstamo disponible");`. 5 se admite, 6 y -1 quedan fuera, texto falla conversión. Cambiar >5 por >=5 rechazaría el límite. Variante 0 y 4.

### Difícil

Reutiliza la estructura anterior con n<1 y n>9. Prueba 0 (fuera), 1 y 9 (admitidos), 10 (fuera), abc y vacío (texto). No combines conversión fallida y rango bajo un único aviso: impide identificar el problema. Repite con 8 y -1.

[Regresa al enunciado](../capitulos/03-toma-decisiones-y-valida-texto-con-tryparse.md).
