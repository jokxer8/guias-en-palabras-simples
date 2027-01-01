# 18 · Rectifica tu solución

[Capítulo](../capitulos/18-practicas-intermedias.md) · [Pistas](18-pistas.md)

Conserva tu predicción antes de comparar. Anota error, causa, corrección, comprobación y autonomía.

## Fácil — Informe de inventario

<details>
<summary>Solución razonada y contraste</summary>

Umbral 5: 2,9,3,6; 4 filas. Umbral 9: ninguna; 0. Original: 9,3,2,4,6. Usar > pierde 2 y 9; ordenar solo por cantidad conserva 9 antes de 2. Añade comparación inclusiva y desempate; repite con umbral 7: 3,6. Alternativa: tabla ordenada manualmente con ambos criterios.

**Rectificación:** registra tu nuevo caso y si necesitaste ayuda; compara antes y después.

</details>

## Intermedia — Diagnóstico de copia

<details>
<summary>Solución razonada y contraste</summary>

A coincide, B no: 7 frente a 0. Rechaza recuperación; cantidad de archivos no prueba integridad. Preserva original y usa nuevo destino de extracción; repite cotejo de ambos, solo acepta si ambos coinciden. Si reintento B contiene Papel: 7 pero A cambia a Lápiz: 3, conjunto sigue rechazado. Registra rutas, textos y fecha, no ejecutes eliminación automática.

**Rectificación:** registra tu nuevo caso y si necesitaste ayuda; compara antes y después.

</details>

## Difícil — Cambia proveedor y conserva regla

<details>
<summary>Solución razonada y contraste</summary>

P×3: A=12, B=21. Z×3=0; X×3 error sin total. P×0=0; P×−1 error. Contrato: buscar código y devolver presencia y precio; regla rechaza negativo, consulta fuente, si ausente error, si presente multiplica. SQL fijo SELECT Valor FROM Precio WHERE Codigo = @codigo; parámetro recibe código, no concatenación; se presupone Codigo único en este catálogo. Convertir ausencia en cero hace que X parezca válido; fijar precio 4 ignora B. Corrige ambos y repite Q ausente cantidad 0: también error por la regla explícita. No afirmar ejecución SQL ni persistencia.

**Rectificación:** registra tu nuevo caso y si necesitaste ayuda; compara antes y después.

</details>
