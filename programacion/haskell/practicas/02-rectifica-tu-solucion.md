# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-valores-tipos-y-funciones.md) · [Pistas](02-pistas.md)

Abre después de resolver. Los resultados previstos de esta clave no son ejecuciones de Haskell.

<details><summary>Fácil · Vasos</summary>

~~~haskell
vasos :: Integer -> Integer
vasos bandejas = bandejas * 6
main = print (vasos 2)
~~~

Para entradas 0, 2 y 5 se esperan 0, 12 y 30. Una regla fija de 6 falla para cero y varias bandejas; sumar 6 en vez de multiplicar también falla. Puedes escribir `6 * bandejas` con la misma intención. Repite con una bandeja de 9 unidades y entradas 0 y 4.

</details>

<details><summary>Intermedia · Fichas</summary>

~~~haskell
fichas :: Integer -> Integer
fichas invitados = invitados * 3 + 2
main = print (fichas 4)
~~~

Para 0, 1 y 4 se esperan 2, 5 y 14. La reserva se agrega al total de fichas de los invitados y no se multiplica por cada persona. Si usaste `invitados * (3 + 2)`, el resultado para cero sería 0 y para cuatro sería 20; esos datos muestran que la regla equivocada no reserva para el grupo. `2 + 3 * invitados` es equivalente. Repite con 4 fichas por persona, reserva de 1 y grupos de 0 y 3.

</details>

<details><summary>Difícil · Tornillos y diagnóstico</summary>

~~~haskell
tornillos :: Integer -> Integer
tornillos equipos = equipos * 5 + 1
main = print (tornillos 3)
~~~

Para cero, la expresión correcta da 1 y la defectuosa `(equipos + 1) * 5` da 5. Para tres, la correcta da 16 y la defectuosa 20. Ambas fórmulas entregan Integer, de modo que una comprobación de tipo no decide cuál expresa la regla. Prueba también `tornillos "3"`: entrega texto en lugar del entero requerido y debe rechazarse. No se necesita cambiar la firma para una entrada mal escrita; distingue el fallo de tipo del error matemático. Otra solución correcta es `1 + 5 * equipos`. Repite con 8 tuercas por grupo y una reserva de 2; compara casos 0 y 5.

</details>

Registra si consultaste una pista, una respuesta o ninguna ayuda. Si no existe entorno, indica esa limitación por separado.
