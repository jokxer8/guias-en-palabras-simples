# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-variables-numeros-y-texto.md) · [Capítulos](../capitulos/README.md)

Consulta al terminar tu intento. Los resultados son previstos, no salidas acreditadas de Ruby.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~ruby
paquetes = 4
precio = 6
importe = paquetes * precio
puts(importe)
paquetes = 1
importe = paquetes * precio
puts(importe)
paquetes = 0
importe = paquetes * precio
puts(importe)
~~~

Espera 24, 6 y 0. Cada asignación asocia un valor nuevo al nombre; el producto debe recalcularse para cada cantidad. Si escribiste una suma, el primer caso da 10 y el último 6; si omitiste la fórmula siguiente, se conserva el importe anterior. Corrige y vuelve a probar con 2 paquetes a 6 (12).

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~ruby
metros = 7
puts(metros / 2)
puts(metros / 2.0)
metros = 8
puts(metros / 2)
puts(metros / 2.0)
~~~

Espera 3, 3.5, 4 y 4.0. La última representación decimal puede variar según entorno de visualización; la cantidad es cuatro. El caso de 8 no discrimina truncamiento, el de 7 sí. Si obtienes 3 en ambos casos de 7, revisa si ambos divisores son enteros. Puedes guardar también el divisor en dos variables de tipos distintos. Repite con 9 metros y 2 mesas: 4 y 4.5.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~ruby
zona = "A"
puesto = "12"
puts(zona + puesto)
horas = 0
p(horas)
horas = nil
p(horas)
horas = 2
precio = 7
total = horas * precio
puts(total)
horas = 5
total = horas * precio
puts(total)
~~~

Espera A12, 0, nil, 14 y 35. + une las cadenas sin convertir el puesto a número; p distingue 0 de nil. Solo calcula cuando horas vuelve a tener datos numéricos. Si sale 14 dos veces, comprueba si la segunda multiplicación falta o sucede antes de reasignar horas. Corrige y comprueba los dos importes. También es válido usar archivos separados para los estados de horas, con las mismas salidas identificadas. No es una prueba de validación de entradas.

</details>

**Nuevo intento:** clave C03, horas conocidas cero y horas no informadas, después calcula 3 y 7 horas a 4 unidades. Comprueba cada caso y anota qué ayuda necesitaste.
