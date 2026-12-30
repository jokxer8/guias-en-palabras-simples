# 14 · Rectifica tu solución

[Capítulo](../capitulos/14-usa-http-y-administra-recursos.md) · [Pistas](14-pistas.md)

Antes de comparar, conserva tu predicción. Si detectas una diferencia, escribe su causa, corrige una decisión y repite con los datos alternativos.

## Fácil · Clasifica respuestas

<details>
<summary>Solución razonada y contraste</summary>

A aviso; B éxito HTTP sin aviso; C error HTTP; D fallo transporte. Si solo comprueba cuerpo no vacío acepta C; exige estado y texto.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

## Intermedia · Administra tres recursos

<details>
<summary>Solución razonada y contraste</summary>

Un C; tres ámbitos using, incluso R2; dispones C al final de su dueño. Crear tres clientes contradice reutilización.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

## Difícil · Prueba frontera y caída

<details>
<summary>Solución razonada y contraste</summary>

199 no éxito; 200 y 299 sí; 300 no; excepción transporte. >=200 sin límite acepta 300; >200 rechaza 200. Repite con 204 vacío.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

