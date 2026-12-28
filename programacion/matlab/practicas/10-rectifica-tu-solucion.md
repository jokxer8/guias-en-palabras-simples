# 10 · Rectifica tu solución

[← Capítulo](../capitulos/10-sistemas-lineales-y-descomposicion.md) · [Capítulos](../capitulos/README.md)

Consulta después de tu intento. Resultados previstos; la validación del entorno tiene su registro separado.

<details><summary>Reto Fácil · Respuesta y razonamiento</summary>

x=[2;5], pues 2+2×5=12 y 3×2+5=11. Con x=A\b, r=A*x-b y max(abs(r)), el valor previsto es cero. Si resuelves únicamente la primera ecuación, (4,4) también da 12 pero falla en la segunda. Repite con b=[11;13]; sustitución permite detectar precios cruzados.

</details>

<details><summary>Reto Intermedia · Respuesta y razonamiento</summary>

d=decomposition(A); x1=d\b1=[2;3], x2=d\b2=[3;4]. Reconstrucción: [13;8] y [18;11]. El residuo debe ser cercano a cero para ambos. Copiar x1 para el segundo da [13;8] y no cumple. Otra opción es A\b1 y A\b2 por separado; comprueba mismos resultados. Repite con b=[23;14].

</details>

<details><summary>Reto Difícil · Respuesta y razonamiento</summary>

Con [7;14] son compatibles pero no independientes: (3,2) y (1,3) satisfacen ambas. Con [7;15] la segunda exige 15 aunque el doble de 7 es 14: contradicción. A2=[1 2;2 1], b2=[7;8]; x=A2\b2=[3;2], ambas ecuaciones 7 y 8. Verifica que no son filas proporcionales. Repite con totales [8;7]. No aceptes un resultado de matriz singular por un residuo pequeño.

</details>

**Un intento nuevo sin consultar:** Con A=[1 2;2 1], b=[8;7], obtén y sustituye los precios. Anota evidencia y grado de ayuda.

<details><summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h: x=[2;3]; 2+6=8, 4+3=7. 7 días: [3;4] para [11;10], [5;1] para [7;11]; reconstrucciones exactas. 30 días: A cambió, prepara d nueva; x=[11/5;13/5] (2.2 y 2.6), 2.2+3×2.6=10 y 2×2.2+2.6=7; residuo próximo a cero.

</details>
