# Rectifica tu solución · capítulo 15

[← Capítulo y enunciados](../capitulos/15-pruebas-mantenimiento-y-extensiones.md) · [Pistas](15-pistas.md)

Consulta después de intentar. Acepta otros procedimientos si cumplen la misma regla y casos de prueba.

## Fácil

<details>
<summary>Resultado, diagnóstico y reintento</summary>

2→4, 3→4, 4→7. Una condición peso < 3 pierde la igualdad; corrige <= y vuelve a comprobar. Repite con límite 6 y pesos 5,6,7; espera 4,4,7.

</details>

## Intermedia

<details>
<summary>Resultado, diagnóstico y reintento</summary>

False,False,True,True,True,False. La variante cantidad = 4 rechaza los interiores. Corrige con cantidad > 0 AndAlso cantidad <= 4. Repite con máximo 2 y -1,1,2,3: False,True,True,False.

</details>

## Difícil

<details>
<summary>Resultado, diagnóstico y reintento</summary>

0,8,13,15. Multiplicar el bono produce 25 y 30 en 5 y 6; corrige sumando 3 una vez. No requiere reflexión ni extensión. Repite 3,5,8→6,13,19.

</details>

<a id="repasos-individuales"></a>

## Repasos individuales

<details>
<summary>Soluciones después del intento</summary>

- 2,2,6; < falla para 8.
- False,False,True,True,False; prueba interior 2 además del extremo.
- 0,9,17,32; > pierde bono en 4 y da 12.

</details>
