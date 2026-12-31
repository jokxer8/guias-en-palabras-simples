# 15 · Rectifica tu solución

[Capítulo](../capitulos/15-protege-datos-y-gestiona-secretos.md) · [Pistas](15-pistas.md)

Conserva tu predicción antes de comparar. Anota error, causa, corrección, comprobación y autonomía.

## Fácil · Clasifica necesidades

<details>
<summary>Solución razonada y contraste</summary>

A hash SHA-256 y comparación confiable; B verificador especializado con sal individual y trabajo ajustado; C almacén protegido y acceso mínimo. Nunca registra B/C. Si C recibe un hash, no recupera la credencial. Repite con token de servicio y comprueba que no aparezca en registro. Alternativa: almacén de credenciales aprobado.

**Rectificación:** registra el resultado del reintento y si lo lograste sin ayuda.

</details>

## Intermedia · Contrasta bytes

<details>
<summary>Solución razonada y contraste</summary>

P coincide; Q y R cambian. SHA-256 de abc empieza BA7816BF; tamaño igual de R no garantiza contenido. Corrige comparación de tamaño por huella confiable; repite con abc y abC (case distingue bytes).

**Rectificación:** registra el resultado del reintento y si lo lograste sin ayuda.

</details>

## Difícil · Revisa una ficha de diseño

<details>
<summary>Solución razonada y contraste</summary>

Registrar solo resultado; rechazar SHA-1 y elegir KDF especializada con sal; separar y controlar custodia de clave. Usa marcador inventado para inspección de registro, comprueba sales distintas, ensaya restauración autorizada. Si una copia falla, no declares éxito. Repite con copia inaccesible y decide mantener pendiente. No valida por sí solo un producto de seguridad.

**Rectificación:** registra el resultado del reintento y si lo lograste sin ayuda.

</details>
