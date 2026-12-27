# Rectifica tu solución · Capítulo 07

[Volver al capítulo](../capitulos/07-ordena-una-lista-pequena-paso-a-paso.md)

Consulta después de intentar. Las comprobaciones descritas son resultados modelo; no representan ejecución individual.

## Fácil · reconoce

<details>
<summary>Ver razonamiento, error y comprobación</summary>

[5]→[1,5]→[1,3,5]. No descartes 5 al moverlo. Repite [4,2,3].

</details>

## Intermedia · transfiere

<details>
<summary>Ver razonamiento, error y comprobación</summary>

[1,2,3b,3a]. El primer 3 es b porque llegó antes; ordenar las letras pondría a antes de b y no cumpliría. Conserva las cuatro fichas, verificando que [3b,2,3a,1] no se altere si trabajas con una copia. Prueba otra entrada [2b,1,2a] y revisa cuál 2 debe encontrarse primero al buscar por valor.

</details>

## Difícil · decide

<details>
<summary>Ver razonamiento, error y comprobación</summary>

En [2b,2a], con parada estricta `anterior < actual` la igualdad es falsa y el bucle mueve 2b: termina [2a,2b]. Con parada `anterior ≤ actual`, la igualdad detiene el movimiento y queda [2b,2a]. Ambas listas numéricas aparentan estar ordenadas; solo la segunda conserva el orden de llegada. Repite [1b,2,1a] y luego [3,2,1]; explica por qué sin empates no detectarías el defecto.

</details>
