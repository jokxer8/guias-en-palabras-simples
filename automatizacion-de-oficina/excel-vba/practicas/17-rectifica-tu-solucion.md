# Rectifica tu solución · capítulo 17

[← Capítulo y enunciados](../capitulos/17-practicas-avanzadas.md) · [Pistas](17-pistas.md)

Consulta después de intentar; acepta alternativas que respeten todos los casos. Registra ayuda y vuelve a intentar.

## Fácil

<details>
<summary>Resultado, diagnóstico y reintento</summary>

A=13, B=2, total 15, dos filas por grupo. Ante 2 y 2 verifica agregación, no borres B/0. Repite A/1,B/0,A/0,B/5: A=1, B=5.

</details>

## Intermedia

<details>
<summary>Resultado, diagnóstico y reintento</summary>

Antes Este=10, Oeste=1, total 11; después Este=17,Oeste=1,total18. Recuento Este 2→3, Oeste 2. Si permanece 10 revisa A1:B6 o tabla y actualiza. Repite agregando Oeste/3: total 21.

</details>

## Difícil

<details>
<summary>Resultado, diagnóstico y reintento</summary>

Antes Caja=9, Papel=8,total17; después Caja=12,Papel=8,total20. Reporte 3,2 son recuentos iniciales, no sumas. Escribe macro SumIf en Resumen usando A2:A7 y B2:B7 tras agregar (antes fila 6); crea tabla dinámica con esos datos y Suma. Si queda 9, origen obsoleto; actualiza y verifica 12. Repite con Papel/6 adicional: Papel14,total26.

</details>

<a id="repasos-individuales"></a>

## Repasos individuales

<details>
<summary>Soluciones después del intento</summary>

- A3, B2,total5; recuentos 2,1.
- C10,D1 antes, C10,D5 después; totales 11 y 15, recuento 3→4.
- E10,F3,total13; 2 y 1 eran recuentos posteriores, no importes.

</details>
