# 15 · Rectifica tu solución

[← Capítulo](../capitulos/15-diagnostico-rendimiento-y-buenas-practicas.md) · [Capítulos](../capitulos/README.md)

Consulta después del intento.

<details>
<summary>Reto Fácil · Respuesta y razonamiento</summary>

0,5,5. Con >, 12 da 0; corrige a >= y repite. Nuevo ensayo: 10,12,16 da 0,5,5; registra si la prueba fue ejecutada.

</details>

<details>
<summary>Reto Intermedia · Respuesta y razonamiento</summary>

[6 0 15] y [3 12 0] en ambos. Un desplazamiento de índice altera posición aunque suma coincida; corrige y verifica cada valor. Reintenta [0 3 1]→[0 9 3]. Sin entorno solo predicción, no tiempo.

</details>

<details>
<summary>Reto Difícil · Respuesta y razonamiento</summary>

La primera acepta -1,0,4,6; la segunda solo 0,4,6. Corrige con ambas condiciones. Reintenta -2,1,5,8: segunda acepta 1 y 5. Sin diferencia robusta prioriza claridad; no compares velocidades de reglas distintas.

</details>

<details>
<summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h: 0,6,6. 7 días: [8 4 0], total 12; una suma no comprueba las posiciones. 30 días: 0,1,2,3,4,5 discriminan mínimo, interior y máximo; 1 a 4 admitidos, 0 y 5 no.

</details>

**Nuevo intento:** aplica el cambio y conserva la evidencia de autonomía y entorno.
