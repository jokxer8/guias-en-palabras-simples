# Pistas · 06 · Funciones, estadísticas y ventanas

[Regresa al enunciado](../capitulos/06-funciones-estadisticas-y-ventanas.md) · [Rectifica después del intento](06-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

AVG es suma dividida por mediciones

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué total dan10 y20?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Cuenta filas y calcula ambas funciones

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT COUNT(*),SUM(importe),AVG(importe) ...

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

GROUP BY separa categorías

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

A tiene3,5 y B2,8: cómo distinguir?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Agrupa por nombre y muestra tres métricas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Construye el informe por grupo con `GROUP BY ___` y elige las tres agregaciones que explican cantidad, suma y promedio.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Ventana conserva detalle

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué criterio decide empate de importe?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Agrega ID distinto y ordena por importe,ID

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`ROW_NUMBER() OVER(PARTITION BY grupo ORDER BY importe ___, id ___)`: decide direcciones y verifica orden con el empate.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo 06](../capitulos/06-funciones-estadisticas-y-ventanas.md) · [Capítulos](../capitulos/README.md)

Usa UNION ALL y SELECT 5, 'Arte', 30 FROM dual. Dos importes iguales se cuentan por separado. ID ascendente desempata dentro de la ventana.

**Resultados esperados; ejecución pendiente.**

</details>
