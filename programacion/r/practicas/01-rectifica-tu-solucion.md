# 01 · Rectifica tu solución

[← Capítulo](../capitulos/01-entorno-y-primer-calculo.md) · [Pistas](01-pistas.md)

Consulta después del intento. Las salidas indicadas son esperadas, no ejecutadas aquí.

## Fácil

~~~r
print(5 + 2 + 8)
print(5 + 0 + 8)
~~~

15 y 13 libros. Si el código muestra 15 en ambos casos, verifica si se escribió un total fijo o se dejó intacta la segunda expresión. Corrige solo ese dato y comprueba también con 3, 0 y 1 (4 libros).

## Intermedia

~~~r
print((20 + 10 + 30) / 3)
print((20 + 10 + 0) / 3)
~~~

20 y 10 minutos por sesión. Si se obtiene 40 en el primer caso, puede haberse dividido solo el último término: 20 + 10 + 30 / 3. Agrupa los tres minutos antes de dividir. Cambia los minutos a 12, 6 y 0 para comprobar 6 minutos por sesión. Otras expresiones equivalentes son válidas si computan la suma y dividen por el número de sesiones.

## Difícil

~~~r
print(12 + 8)
print(3 + 1)
print((12 + 8) / (3 + 1))
print(4 + 8)
print(3 + 1)
print((4 + 8) / (3 + 1))
~~~

20 km, 4 horas y 5 km/h; segundo caso 12 km, 4 horas y 3 km/h. Un posible programa anterior es 12 + 8 / (3 + 1), que da 14: solo divide los 8 km y después suma 12, en vez de dividir toda la distancia. Corrige el grupo del numerador; prueba el caso original y el segundo. Repite con 6 km en 3 horas y 6 km en una hora: esperas 12 km, 4 horas y 3 km/h, no la suma de las velocidades individuales. Acepta otras expresiones equivalentes que respeten las unidades.

Registra tu nivel de ayuda y una nueva predicción. Volver a leer una solución no equivale a resolver de forma autónoma.
