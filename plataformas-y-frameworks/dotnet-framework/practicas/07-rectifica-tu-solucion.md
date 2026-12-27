# 07 · Rectifica tu solución

[Capítulo](../capitulos/07-gestiona-ajustes-expresiones-regulares-y-cache.md) · [Pistas](07-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Patrón</summary>

AB válido; A y ab inválidos. Si usas [A-Z]+ sin longitud fija acepta A. Si usas IgnoreCase acepta ab; evita ambas opciones.

</details>

<details>
<summary>Intermedia · Letra y cuatro dígitos</summary>

C1234 válido; CC1234 y c1234 inválidos; retirada de C1234 deja ausencia (null). No es persistencia.

</details>

<details>
<summary>Difícil · Tres dígitos</summary>

Solo 123 válido. Si válido pero absent, distingue no agregado, clave distinta y retirada/expiración; inspecciona primero cache.Contains. No confundas ausencia con valor cero.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
