# Rectifica tu solución · capítulo 18

[← Capítulo y enunciados](../capitulos/18-practicas-avanzadas.md) · [Pistas](18-pistas.md)

Consulta después de intentar; acepta alternativas que respeten todos los casos. Registra ayuda y vuelve a intentar.

## Fácil

<details>
<summary>Resultado, diagnóstico y reintento</summary>

True/3, False/3, True/7, False/7. Sustituye comparador > por >= y perderás el llenado exacto; restaura y prueba 2,5.

</details>

## Intermedia

<details>
<summary>Resultado, diagnóstico y reintento</summary>

True/2, False/2, True/6; aceptaciones 2. Usa File.Exists antes de WriteAllText; informe puede ser Saldo: 6; aceptaciones: 2. En segundo intento muestra destino ocupado y deja RESERVADO intacto. Reintenta con otro nombre libre.

</details>

## Difícil

<details>
<summary>Resultado, diagnóstico y reintento</summary>

A: True/3, False/3, False/3, True/8; B: True/2, False/2. Informe A=8, B=2. Si se altera antes de validar, el rechazo de 6 deja A=9; mueve la asignación después del If. Repite A 4,5 y B 8,1: A 4, B 8.

</details>

<a id="repasos-individuales"></a>

## Repasos individuales

<details>
<summary>Soluciones después del intento</summary>

- True/2, False/2, True/3.
- A True/4, False/4; B True/2, False/2.
- No escribas destino existente; en nuevo guarda saldo 5 y aceptaciones 3, lee y compara.

</details>
