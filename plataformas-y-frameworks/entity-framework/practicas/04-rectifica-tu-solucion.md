# 04 · Rectifica tu solución

[Capítulo](../capitulos/04-define-reglas-con-fluent-api.md) · [Pistas](04-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Luz</summary>

Luz válida (3), Luces inválida (5), null inválida. Una regla solo de longitud no garantiza obligatoriedad.

</details>

<details>
<summary>Intermedia · Equipo</summary>

AB123 pasa, ABC123 y null fallan. Consulta contexto nuevo: una fila AB123. Si no se rechaza null, revisa IsRequired y evidencia de validación.

</details>

<details>
<summary>Difícil · Código</summary>

AB1 válida, ABC1 y null inválidas. Si inspección de objeto muestra ABC1, ejecuta validación y verifica modelo; no guardes inválidos para forzar prueba.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
