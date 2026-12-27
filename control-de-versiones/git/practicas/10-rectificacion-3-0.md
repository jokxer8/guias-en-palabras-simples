# Rectifica tu solución · Capítulo 10

[Volver al capítulo](../capitulos/10-entrega-y-recupera-una-version.md)

Consulta después de intentar. Las comprobaciones descritas son resultados modelo; no representan ejecución individual.

## Fácil · reconoce

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Etiqueta muestra 3, HEAD 4. Etiquetar después del cambio daría 4 y falla comparación. Repite 5 y 6.

</details>

## Intermedia · transfiere

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Etiqueta mantiene versión anterior; revert crea otro commit con contenido recuperado. Identificadores distintos aunque texto coincida. Repite sala 1→2→revert.

</details>

## Difícil · decide

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Rama puede estar actualizada, etiqueta no; envíala solo si está autorizada y verifica que apunta a revisión correcta. No declares entrega al ver solo rama. Repite v0.2.

</details>
