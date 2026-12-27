# Rectifica los retos del capítulo 07

[Volver al capítulo](../capitulos/07-conecta-tu-repositorio-con-un-remoto-privado.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** origin apunta al destino previsto; todavía sin contenido nuevo..

**Razón y comprobación:** `remote add origin URL` registra dirección, no transfiere; `ls-remote --heads` consulta referencias; `push -u` envía rama y configura seguimiento. URL sin credenciales. Si tu resultado difiere, localiza la primera decisión distinta. Si aparece rama remota inesperada o error de autenticación, detente; no publiques claves ni fuerces.

## Intermedia · transfiere

**Resultado:** remoto y local coinciden; no incluir secretos..

**Razón y comprobación:** `remote add origin URL` registra dirección, no transfiere; `ls-remote --heads` consulta referencias; `push -u` envía rama y configura seguimiento. URL sin credenciales. Si tu resultado difiere, localiza la primera decisión distinta. Si aparece rama remota inesperada o error de autenticación, detente; no publiques claves ni fuerces.

## Difícil · decide

**Resultado:** detener envío, identificar origen/ramas; no usar --force..

**Razón y comprobación:** `remote add origin URL` registra dirección, no transfiere; `ls-remote --heads` consulta referencias; `push -u` envía rama y configura seguimiento. URL sin credenciales. Si tu resultado difiere, localiza la primera decisión distinta. Si aparece rama remota inesperada o error de autenticación, detente; no publiques claves ni fuerces.
