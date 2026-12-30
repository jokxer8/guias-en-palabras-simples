# 14 · Rectifica tu solución

[Capítulo](../capitulos/14-practicas-faciles.md) · [Pistas](14-pistas.md)

Antes de comparar, conserva tu predicción. Si detectas una diferencia, escribe su causa, corrige una decisión y repite con los datos alternativos.

## Fácil · Identifica la entidad

<details>
<summary>Solución razonada y contraste</summary>

Id22 cambia a Sol, Id21 sigue Río e Id23 Mar. Agrupar por título habría afectado dos filas. Repite con dos títulos distintos.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

## Intermedia · Comprueba persistencia

<details>
<summary>Solución razonada y contraste</summary>

Antes: base 31,32; tras Add sigue 31,32 en base, contexto tiene 33 pendiente; tras guardado correcto lectura 31,32,33. Si falla no hay confirmación de 33; investigar sin fingir éxito.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

## Difícil · Valida un modelo

<details>
<summary>Solución razonada y contraste</summary>

null inválido; AB12 válido; AB123 inválido; X válido; propiedad Codigo y columna codigo no son identidad por sí mismas. Un mutante <4 rechaza AB12; repetir con longitud 4 distinta.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

