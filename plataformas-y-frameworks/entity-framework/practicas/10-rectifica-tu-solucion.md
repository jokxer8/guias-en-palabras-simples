# 10 · Rectifica tu solución

[Capítulo](../capitulos/10-carga-relaciones-y-evita-consultas-repetidas.md) · [Pistas](10-pistas.md)

Modelos razonados; consulta después de intentar. No son registros de ejecución.

<details>
<summary>Fácil · Vacío válido</summary>

Ambas rutas A1/B0; Include espera 1 SELECT, explícita 3. Sin Include A0/B0; B coincide pero A falla. Restaura, cambia Sol por dos libros y repite.

</details>

<details>
<summary>Intermedia · Solo uno</summary>

Single C, Load de su colección, C1; dos SELECT esperados: padre e hijos. Include de todos trae datos innecesarios aunque haga un SELECT. Si filtras C tras materializar todos, ya recuperaste más padres de los necesarios. Repite con B: B0 sin perder el padre.

</details>

<details>
<summary>Difícil · Decisión por evidencia</summary>

Esperado W1/X2/Y0/Z2; Include reduce de cinco a una consultas de datos en este escenario. Una consulta que omite las relaciones devolvería ceros con contexto limpio; Y no basta como comprobación. Conserva mismos conteos y verificación de W, X y Z. Repite con Y=1 y prueba que no se pierde una colección.

</details>

Registra tu autonomía y repite el nuevo caso antes de cerrar.
