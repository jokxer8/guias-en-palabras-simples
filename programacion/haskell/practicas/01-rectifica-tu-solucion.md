# 01 · Rectifica tu solución

[← Capítulo](../capitulos/01-entorno-y-primer-programa.md) · [Pistas](01-pistas.md)

Abre solo tras registrar una predicción y un intento. Son respuestas razonadas, no nuevas ejecuciones.

<details><summary>Fácil · Dos cantidades</summary>

GHCi acepta `6 + 5` y `6 + 7` con resultados previstos 11 y 13. El primer número no cambia; al segundo se añaden dos cajas. Si anotaste 12 para el segundo, comprueba que sumaste las dos nuevas a las cinco originales. Una expresión equivalente como `6 + 5 + 2` también vale. Repite con 9 cajas pequeñas, 4 grandes y una nueva.

</details>

<details><summary>Intermedia · Cambia un aviso</summary>

~~~haskell
main = putStrLn "Turno disponible"
~~~

Después, en el mismo archivo de prueba:

~~~haskell
main = putStrLn "Turno ocupado"
~~~

Se esperan los avisos exactos sin comillas. La acción no cambia de nombre, solo cambia su argumento de texto. Si faltan comillas o hay un mensaje viejo, verifica sintaxis y guarda, carga y ejecuta según 01. Un archivo en Playground es equivalente si ejecuta el programa actualizado. Repite con «Sala abierta» y «Sala cerrada» y verifica cada versión.

</details>

<details><summary>Difícil · Diagnóstico de versión</summary>

La hipótesis es que GHCi conserva la definición que había cargado cuando el aviso contenía Fila A. Comprueba que el editor guardó el archivo correcto con este texto:

~~~haskell
main = putStrLn "Fila B"
~~~

En GHCi pide `:reload`. Si carga satisfactoriamente, ejecuta `main` y se espera Fila B; si falla la carga, no interpretes una salida antigua como éxito. Si persiste Fila A, contrasta nombre y carpeta y solicita `:load Main.hs` desde la carpeta correcta. Una sesión nueva que carga el mismo archivo es otra comprobación válida. Repite el diagnóstico con avisos «Mesa 1» y «Mesa 2».

</details>

Registra la ayuda necesaria y qué evidencia obtuviste. No acredites ejecución si no hubo entorno.
