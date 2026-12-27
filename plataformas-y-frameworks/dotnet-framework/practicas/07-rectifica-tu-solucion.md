# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-gestiona-ajustes-expresiones-regulares-y-cache.md) · [Pistas](07-pistas.md)

Usa `value="\A[A-Z][0-9]{4}\z"` en el elemento add de App.config, con una sola barra invertida en cada ancla. C1234 produce True, True, True; CC1234 y c1234 producen False, False, True. Cada ejecución utiliza una caché distinta del proceso anterior.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.
