# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-variables-tipos-y-operadores.md) · [Pistas](02-pistas.md)

Consulta después de intentar; salidas esperadas, ejecución R pendiente.

## Fácil

~~~r
codigo <- "004"
piezas <- 12
abierta <- TRUE
print(codigo)
print(piezas)
print(abierta)
print(typeof(codigo))
print(typeof(piezas))
print(typeof(abierta))
codigo <- "009"
piezas <- 0
abierta <- FALSE
print(codigo)
print(piezas)
print(abierta)
print(typeof(codigo))
print(typeof(piezas))
print(typeof(abierta))
~~~

Primer conjunto: "004", 12, TRUE; segundo: "009", 0, FALSE. Tipos character, double y logical en ambos. Si el primer tipo es double, perdiste el sentido del código al retirar comillas. Si el último es character, probablemente escribiste "TRUE" como texto. Corrige y comprueba una tercera caja "010", 1 pieza y TRUE.

## Intermedia

~~~r
cajas <- 15
personas <- 2
media <- cajas / personas
print(media)
cajas <- 18
print(media)
media <- cajas / personas
print(media)
~~~

7.5, 7.5 y 9 cajas por persona. La media intermedia conserva el resultado anterior. Si la última salida no cambia, revisa que se ejecutó la asignación con la división después de modificar cajas. Repite con 20 cajas para obtener 10, conservando dos personas. Se acepta otra denominación de las variables si actualiza la cuenta y explica el estado.

## Difícil

~~~r
codigo <- "0012"
print(codigo)
duracion <- 40
indicador <- duracion > 30
print(indicador)
duracion <- 30
indicador <- duracion > 30
print(indicador)
duracion <- 20
indicador <- duracion > 30
print(indicador)
~~~

TRUE, FALSE, FALSE. Una regla de mayor o igual (símbolo >=, que incluye igualdad) produciría TRUE con 30. También podría existir un dato anterior sin actualizar el indicador: comprueba que el cálculo se ejecute después de cada asignación. Mantén la comparación estricta y repite las tres duraciones; una solución que escriba TRUE o FALSE fijos no demuestra la regla. Repite con 31 y 29 para distinguir dos valores cercanos a 30.

Registra ayuda, causa y un caso corregido independientemente. Que las salidas coincidan no garantiza comprensión.
