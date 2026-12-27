# Rectifica los retos del capítulo 24

[Volver al capítulo](../capitulos/24-comprueba-documentacion-al-abrir-una-propuesta.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** contenido pasa, vacío y ausente fallan..

**Razón y comprobación:** YAML usa sangría; `test -s` comprueba existencia con contenido; `$?` lee salida anterior; `permissions` limita acceso. Si tu resultado difiere, localiza la primera decisión distinta. Si falla checkout, la prueba de archivo no se ejecutó; revisar causa.

## Intermedia · transfiere

**Resultado:** comprobación de contenido falló..

**Razón y comprobación:** YAML usa sangría; `test -s` comprueba existencia con contenido; `$?` lee salida anterior; `permissions` limita acceso. Si tu resultado difiere, localiza la primera decisión distinta. Si falla checkout, la prueba de archivo no se ejecutó; revisar causa.

## Difícil · decide

**Resultado:** test pendiente; diagnosticar checkout con mínimo acceso y prueba local separada..

**Razón y comprobación:** YAML usa sangría; `test -s` comprueba existencia con contenido; `$?` lee salida anterior; `permissions` limita acceso. Si tu resultado difiere, localiza la primera decisión distinta. Si falla checkout, la prueba de archivo no se ejecutó; revisar causa.
