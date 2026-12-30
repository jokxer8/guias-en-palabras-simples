# 13 · Rectifica tu solución

[Capítulo](../capitulos/13-mide-rendimiento-y-prueba-reglas.md) · [Pistas](13-pistas.md)

Antes de comparar, conserva tu predicción. Si detectas una diferencia, escribe su causa, corrige una decisión y repite con los datos alternativos.

## Fácil · Detecta límite

<details>
<summary>Solución razonada y contraste</summary>

>=4: Id3 y 4; >4 solo Id4; >=8 ninguno. La mutación pierde Id3; prueba frontera y vacío.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

## Intermedia · Compara consultas

<details>
<summary>Solución razonada y contraste</summary>

A=4 comandos, B=1 según registro; ambos S1:2,S2:0,S3:1; no prueba velocidad. Si omites S2, resultados diferentes; conserva padre vacío.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

## Difícil · Diseña dos pruebas

<details>
<summary>Solución razonada y contraste</summary>

Id12,13 con >=2; umbral10 vacío. La prueba unitaria comprueba filtro; integración repite en proveedor real, registra log y versiones. Si hay solo modelo, no afirmar ejecución EF6. Repetir con > mutante.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

