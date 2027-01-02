# 02 · Guarda un dato y calcula con escalares

[← Capítulo 01](01-entorno-y-primer-script.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Declarar escalares, calcular una cantidad y mostrar el resultado sin confundir el valor con su nombre.

### Antes de continuar

**Requisitos:** [Capítulo 01](01-entorno-y-primer-script.md): archivo .pl, terminal, print, comillas y salto de línea. Para probar, usa el mismo entorno de práctica Perl 5.

**Recupera:** construye una línea que muestre «Pedido listo» con salto final. Ahora imagina que el precio escrito en un cartel necesita cambiar: conviene tener un nombre con el que puedas localizar ese dato y usarlo varias veces.

## Antes de escribir: un nombre para cada valor

Una **variable escalar** guarda un valor individual, como un número o un texto. Perl usa el sigilo `$` delante del nombre del escalar, por ejemplo `$precio`. Un sigilo es un carácter que indica cómo se accede al dato; no es una moneda ni parte del número. Emplea nombres simples sin espacios; mantén minúsculas. Más adelante veremos otros sigilos.

- `my` declara una variable local, disponible dentro de la zona del programa donde la declaras. `my $precio = 6;` crea el nombre y le asigna el número 6. El signo `=` asigna el valor de la derecha a la variable de la izquierda; no compara valores.
- Los números se escriben sin comillas para estos cálculos. Un texto literal se escribe entre comillas. Perl permite otros usos y conversiones, pero en esta lección trabajamos solo con enteros pequeños válidos.
- `+` suma; `-` resta; `*` multiplica; `/` divide. Los paréntesis agrupan operaciones de modo que se resuelve primero lo que contienen. Sin ellos, multiplicación y división preceden a suma y resta. No dividas entre cero.
- **Interpolación:** al incluir `$precio` dentro de comillas dobles, Perl incorpora el valor actual en el mensaje. Las comillas simples no interpolan variables ni convierten `\n` en un salto; las introducimos para comparar su efecto, no para mensajes con salto.
- `use strict;` activa comprobaciones que ayudan a detectar nombres de variables sin declarar; `use warnings;` activa avisos de posibles problemas. Son instrucciones auxiliares del lenguaje. No demuestran por sí solas que un cálculo sea correcto.

### ¿Por qué?

Reutilizar valores por nombre evita repetir números de forma manual, pero elegir el operador equivocado seguirá siendo un error aunque el programa logre ejecutarse.

### ¿Para qué?

Para representar datos de una pequeña compra y calcular su total, y después comprobar si el mensaje refleja el cálculo en lugar de imprimir el nombre de la variable.

## Del ejemplo a una hipótesis

**Predice primero:** una venta de 3 bolsas a 8 unidades monetarias por bolsa con un descuento fijo de 2. Qué operación representa el total? Qué se mostraría si la cantidad fuera cero mientras el descuento sigue en 2? El segundo caso muestra un límite del modelo que aún no valida reglas comerciales.

<details>
<summary>Ejemplo guiado: declarar, calcular, mostrar y contrastar</summary>

Guarda `venta.pl`.

~~~perl
use strict;
use warnings;
my $cantidad = 3;
my $precio = 8;
my $descuento = 2;
my $total = $cantidad * $precio - $descuento;
print "Total: $total\n";
~~~

Ejecuta `perl venta.pl`. La multiplicación produce 24, luego se resta 2. La línea muestra «Total: 22», con salto final. Cambia cantidad a 2: el total ahora es 14. Cambia el operador de multiplicar por sumar conservando cantidad 3: aparecerá 9 y no corresponde al precio de tres bolsas. Restaura la fórmula y verifica 22 otra vez.

Si quieres ver el contraste de comillas sin modificar la fórmula, sustituye solo la última instrucción por `print 'Total: $total';`. Ahora aparecerá literalmente el nombre con el signo dólar y no habrá salto final. Restaura las comillas dobles y el salto.

Si cambias cantidad a 0, el modelo da -2; no significa que una venta real de cero productos deba pagar un descuento. El modelo no contiene una regla de validez de compra, que estudiaremos con condiciones.

![Cantidad y precio se multiplican; se resta el descuento; print muestra el escalar.](../assets/mapa-02.svg)

</details>

Si Perl dice que un símbolo global requiere nombre explícito, revisa si declaraste la variable con my y si escribiste su nombre igual al usarla; no desactives strict. Si el mensaje muestra literalmente el signo dólar, revisa las comillas. Si el número no coincide, comprueba primero a mano los operadores.

### ¿Cuándo usarlo?

Usa escalares para representar valores simples de una tarea y operaciones conocidas. No uses este cálculo como sistema comercial: aquí se omiten entradas inválidas, moneda decimal, impuestos y redondeos.

### Prácticas independientes

Usa un archivo separado por caso, datos ficticios, y anota la fórmula y las predicciones antes de consultar ayuda. Entrega el archivo, comando, las salidas y por qué cada dato distingue una fórmula correcta de una equivocada.

#### 1 · Fácil — total de material

Un taller requiere 4 cajas a 7 unidades por caja. Declara precio y cantidad y muestra el total con la etiqueta «Costo: ». Luego cambia cantidad a 0. No agregues descuentos.

**Aceptación:** muestra etiqueta y resultado numérico correcto en cada caso, sin el nombre literal del escalar; explica por qué cero detecta una fórmula que suma en lugar de multiplicar.

#### 2 · Intermedia — reparto

Una escuela guarda 30 hojas y recibe otras 6; distribuye el conjunto en 4 grupos iguales. Declara esos tres datos, calcula hojas por grupo y muestra «Por grupo: ». Repite con 18 hojas iniciales y 6 adicionales (4 grupos).

**Aceptación:** resultado correcto en ambos casos; justifica qué se agrupa antes de dividir y qué pasaría si se quitara esa agrupación. No cambies el número de grupos.

#### 3 · Difícil — saldo y mensaje incorrecto

Calcula saldo para una tarjeta de práctica con 25 unidades iniciales, una recarga de 10 y un gasto de 7. Muestra «Saldo: » seguido del resultado, y repite con recarga 0 y gasto 25. Incidencia: alguien obtiene el mensaje literal «Saldo: $saldo» aunque calculó correctamente. Decide una causa, comprueba y demuestra que la reparación no modifica el cálculo.

**Aceptación:** saldo correcto en ambos casos; cero aparece como número, no como dato ausente. Explica el origen del mensaje literal y conserva ambas salidas tras corregirlo.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica la diferencia entre declarar, asignar, calcular e imprimir.
- En 24 h: declara 5 paquetes a 4 unidades y muestra su costo; cambia cantidad a 0.
- En 7 días: reparte 12 más 8 tarjetas en 4 grupos; compara el resultado con y sin paréntesis.
- En 30 días: una ficha imprime «Minutos: $resto»; calcula resto de 45 minutos menos 15, reproduce y corrige las comillas; verifica también 45 menos 45 para distinguir cero de mensaje literal.

[Ver pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. La puntuación acumulativa y entorno se registran por separado.

**Validación:** ejemplo y contrapruebas locales con Perl 5; [registro técnico](../VALIDACION-2027-01-02.md). Aprendizaje de estudiantes pendiente.

Fuentes: [Perlintro](https://perldoc.perl.org/perlintro) · [operadores y cadenas](https://perldoc.perl.org/perlop) · [strict](https://perldoc.perl.org/strict) · [warnings](https://perldoc.perl.org/warnings).

### Cierre del módulo 1

Cuando puedas escribir, ejecutar y diagnosticar un mensaje, calcular con datos nombrados y explicar interpolación, intenta la [evaluación 01–02](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1). Consulta la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md); si necesitas refuerzo, vuelve a los ejemplos 01 y 02. Puedes avanzar al capítulo 03 cuando esté publicado y puedas justificar tus decisiones.

[← Capítulo 01](01-entorno-y-primer-script.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)
