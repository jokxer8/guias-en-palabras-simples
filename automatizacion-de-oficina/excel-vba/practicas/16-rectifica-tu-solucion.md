# Rectifica tu solución · capítulo 16

[← Capítulo y enunciados](../capitulos/16-practicas-intermedias.md) · [Pistas](16-pistas.md)

Consulta después de intentar. Acepta otros procedimientos si cumplen la misma regla y casos de prueba.

## Fácil

<details>
<summary>Resultado, diagnóstico y reintento</summary>

6 y 3; solo encabezado 1 y 0. ultima-1 falla con huecos. Repite encabezado, P2 en A2, A3 vacío, P3 en A4: 4,2.

</details>

## Intermedia

<details>
<summary>Resultado, diagnóstico y reintento</summary>

Abierto L1,L3; Cerrado L2,L4; sin filtro cuatro. ListRows.Count permanece 4. Contar todas como visibles falla. Reintento filtra Estado "Ausente": cero visible, cuatro datos originales; quita filtro.

</details>

## Difícil

<details>
<summary>Resultado, diagnóstico y reintento</summary>

Repetido, Vacío, Repetido, Repetido, Único, Repetido. Contar solo filas anteriores marca erróneamente primeras apariciones; consulta rango completo. Repite A2:A5 N1, n1, vacío, Q2→Repetido,Repetido,Vacío,Único.

</details>

<a id="repasos-individuales"></a>

## Repasos individuales

<details>
<summary>Soluciones después del intento</summary>

- 4,2.
- P2 visible, total 3; sin filtro tres visibles.
- Repetido,Repetido,Vacío,Repetido,Repetido. El algoritmo hacia atrás pierde Q1 y el primer Q3.

</details>
