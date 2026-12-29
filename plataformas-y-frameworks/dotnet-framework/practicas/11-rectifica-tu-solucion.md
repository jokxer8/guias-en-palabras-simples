# 11 · Rectifica tu solución

[Capítulo](../capitulos/11-separa-dependencias-y-diseno.md) · [Pistas](11-pistas.md)

Modelos de razonamiento; consulta tras intentar. No certifican ejecución.

<details>
<summary>Fácil · Dos proveedores</summary>

10 y 45. Si obtienes lo mismo, revisa qué origen se guarda y se consulta; si Total usa literal 2, el segundo falla. Restituye precio.Obtener(). Prueba 7 y 3 con cantidad 2: 14 y 6.

</details>

<details>
<summary>Intermedia · Proveedor sin costo</summary>

0 y 24. Si se trata cero como señal de ausencia, el primer caso cambia injustificadamente. Mantén el contrato y repite con 0 y 8, cantidad 3: 0 y 24.

</details>

<details>
<summary>Difícil · Origen alternativo</summary>

Promoción 3 y 12; fijo 5 y 20. Si Total construye el precio fijo, los dos pedidos terminan iguales. Mueve la selección a Main y conserva el campo. Alternativa válida: proveedor fijo con constructor y composición externa. Reintenta cantidad 2: 6 y 10.

</details>

Registra autonomía y reintenta con los nuevos datos.
