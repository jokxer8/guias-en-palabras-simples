# Rectifica tu solución · 02

[Volver al capítulo](../capitulos/02-guarda-datos-y-calcula-un-resultado.md)


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

Declara `int total = 12; int preparados = 4; int faltan = total - preparados;` y muestra faltan con WriteLine. Espera 8; si usas suma obtendrás 16. Cambia preparados a 12: el saldo debe ser 0.

### Intermedio

Declara `string titulo = "Lectura"; int total = 15; int leidas = 5; Console.WriteLine($"{titulo}: faltan {total - leidas}");`. El primer saldo es 10, después cambia leidas a 15 y sale 0 sin cambiar el título. Si aparecen llaves literales, revisa el $ antes de las comillas. Variante total 20, leídas 3.

### Difícil

En dos pruebas usa `int total = 6; int hechos = 2; Console.WriteLine(total - hechos);` y cambia ambos a 4 y 5. Resultados 4 y -1. La aritmética no tiene un error: el dato 5 supera lo permitido. Todavía no introduzcas if. Anota la futura regla 0≤hechos≤total. Repite con 8/9 y explica.

[Regresa al enunciado](../capitulos/02-guarda-datos-y-calcula-un-resultado.md).
