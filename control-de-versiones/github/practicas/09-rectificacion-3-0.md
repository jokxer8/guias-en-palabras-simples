# Rectifica tu solución · Capítulo 09

[Volver al capítulo](../capitulos/09-leer-un-error-en-actions.md)

Consulta después de intentar. Las comprobaciones descritas son resultados modelo; no representan ejecución individual.

## Fácil · reconoce

<details>
<summary>Ver razonamiento, error y comprobación</summary>

El fallo observado es archivo ausente en localización; posterior no se ejecutó, no otro fallo. Verifica nombre/ruta de revisión. Repite «manual.md no existe».

</details>

## Intermedia · transfiere

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Acceso falló en preparación; prueba no aporta evidencia. Revisar ruta y permisos existentes sin elevar ni pedir secretos. Repite checkout denegado.

</details>

## Difícil · decide

<details>
<summary>Ver razonamiento, error y comprobación</summary>

A fallo antes de validar; B sí llegó a prueba y detectó dato vacío. No presentes ambos como misma causa. Repite A red no disponible, B formato inválido.

</details>
