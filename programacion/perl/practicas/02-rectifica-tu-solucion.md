# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-escalares-interpolacion-y-operadores.md) · [Capítulos](../capitulos/README.md)

Consulta después de intentar. Los nombres y el número de líneas de código pueden cambiar si conservan el comportamiento y la explicación.

<details><summary>Reto Fácil · Respuesta y razonamiento</summary>

~~~perl
use strict;
use warnings;
my $cantidad = 4;
my $precio = 7;
my $total = $cantidad * $precio;
print "Costo: $total\n";
~~~

Se obtiene Costo: 28 y con cantidad 0, Costo: 0. Una suma daría 11 y 7; cambiar a cero descubre el error. Reemplaza + por * si corresponde. Repite con 2 cajas a 9.

</details>

<details><summary>Reto Intermedia · Respuesta y razonamiento</summary>

~~~perl
use strict;
use warnings;
my $inicial = 30;
my $extras = 6;
my $grupos = 4;
my $hojas = ($inicial + $extras) / $grupos;
print "Por grupo: $hojas\n";
~~~

Primero se suman 30+6=36 y luego 36/4=9. En el segundo caso son 24/4=6. Sin paréntesis serían 31.5 y 19.5 respectivamente; detecta la diferencia y repón la agrupación. Otra opción válida es declarar un escalar para la suma y después dividirlo. Repite con 10+6 en 4 grupos.

</details>

<details><summary>Reto Difícil · Respuesta y razonamiento</summary>

~~~perl
use strict;
use warnings;
my $inicial = 25;
my $recarga = 10;
my $gasto = 7;
my $saldo = $inicial + $recarga - $gasto;
print "Saldo: $saldo\n";
~~~

25+10-7=28; 25+0-25=0. Ambas salidas incluyen su número. Si usas comillas simples se verá literalmente Saldo: $saldo; el cálculo sigue intacto. Comprueba que las dobles y el salto están presentes. Repite con 14 iniciales, recarga 0 y gasto 4.

</details>

Registra qué ayuda utilizaste y repite el nuevo caso sin mirar la respuesta.
