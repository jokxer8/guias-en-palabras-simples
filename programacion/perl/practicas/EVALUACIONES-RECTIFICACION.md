# Rectificación acumulativa · Perl

[← Evaluaciones](EVALUACIONES-ACUMULATIVAS.md)

<a name="modulo-1"></a>
## Módulo 1

<details>
<summary>Solución razonada</summary>

~~~perl
use strict;
use warnings;
# ficha de prueba
my $cantidad = 5;
my $precio = 4;
my $cargo = 3;
my $total = $cantidad * $precio + $cargo;
print "Orden 6\n";
print "Total: $total\n";
~~~

La ficha muestra Orden 6 y Total: 23 en líneas distintas. Para cantidad 0 se esperan 3 unidades; para 2, 11 unidades. Si se suman todos los datos en lugar de multiplicar, se obtienen 12, 7 y 9: los casos detectan la regla errónea. Si se omite el salto, las líneas se unen; si se usan comillas simples se ve el nombre literal del escalar. Corrige cada defecto por separado y repite los tres casos. Se acepta cualquier nombre de variable equivalente y una operación partida en dos escalares si conserva la fórmula.

</details>

**Nuevo intento:** ficha «Orden 3» para 4 tarjetas a 6 más 2 de cargo. Prueba también cantidad cero. Registra ayuda y diferencia entre el número y el texto impreso. [Retorno a 02](../capitulos/02-escalares-interpolacion-y-operadores.md).
