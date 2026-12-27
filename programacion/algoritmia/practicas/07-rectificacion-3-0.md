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

[1,2,3a,3b]. Conservar ambas etiquetas prueba que ni se perdió duplicado ni se invirtió empate. Repite [2a,1,2b].

</details>

## Difícil · decide

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Con >= se invierte a,b; con > queda [2a,2b]. Ambos ordenan números, solo el segundo cumple estabilidad. Repite [1a,2,1b].

</details>
