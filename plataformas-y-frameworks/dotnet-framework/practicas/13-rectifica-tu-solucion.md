# 13 · Rectifica tu solución

[Capítulo](../capitulos/13-coordina-tareas-hilos-y-progreso.md) · [Pistas](13-pistas.md)

Antes de comparar, conserva tu predicción. Si detectas una diferencia, escribe su causa, corrige una decisión y repite con los datos alternativos.

## Fácil · Cuenta filas válidas

<details>
<summary>Solución razonada y contraste</summary>

3/4 y fallo; vacío 0/0, sin filas. Si se incrementa antes de revisar, D produce 4/4 falso. Incrementar después y conservar el error; repetir con fallo en B.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

## Intermedia · Escoge la espera

<details>
<summary>Solución razonada y contraste</summary>

A puede usar Task.Run si bloquea; B await directo; C solo interfaz. Envolver B por rutina es innecesario; tocar controles desde A viola la separación.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

## Difícil · Distingue fallo y demora

<details>
<summary>Solución razonada y contraste</summary>

X éxito 5/5; Y fallo 2/5; captura de excepción esperada; vacío 0/0 sin filas. Un mutante que anuncia éxito en cualquier cierre falla Y; repite con fallo en primera fila.

**Rectificación:** conserva el caso esperado y el observado por separado; si difieren, señala la regla incorrecta, modifica solo esa regla y repite con los datos de contraste. Anota autonomía 0–4 y entorno.

</details>

