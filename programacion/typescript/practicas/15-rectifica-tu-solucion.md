# 15 · Rectifica tu solución

[← Capítulo](../capitulos/15-depuracion-y-pruebas.md) · [Capítulos](../capitulos/README.md)

Consulta después del intento.

<details>
<summary>Reto Fácil · Respuesta y razonamiento</summary>

false,true,true,true,false; con > falla 2. Corrige >=. Reintenta 0,2,3,5,8; mismos booleanos respectivamente.

</details>

<details>
<summary>Reto Intermedia · Respuesta y razonamiento</summary>

0,6,16 correctos; variante 0,3,8 falla 3 y 8. "3" no cumple number; no digas que un resultado de Node valida tipos. Restaura n*2. Reintenta 1 y 11→2,22.

</details>

<details>
<summary>Reto Difícil · Respuesta y razonamiento</summary>

Correcto "sin dato","0","5"; !n confunde 0 con ausencia. Restaura comprobación null y repite null,0,9. Si tsc falla, resuelve diagnóstico y comprueba salida nueva; ejecución sin comprobación no acredita compilación.

</details>

<details>
<summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h: false,true,true,true,false. 7 días: 2/0,4/4,6/8; el 2 no distingue reglas. 30 días: "0", "sin dato", "8"; un texto inválido debe revisarse con tsc por separado.

</details>

**Nuevo intento:** aplica el cambio y conserva la evidencia de autonomía y entorno.
