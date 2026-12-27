# Rectifica los retos del capítulo 11

[Volver al capítulo](../capitulos/11-practicas-faciles-reconoce-que-guardo-git.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** staged B; diff C..

**Razón y comprobación:** `status` muestra trabajo actual; `diff --staged` muestra selección; `show` lee archivo histórico sin cambiar rama. Si tu resultado difiere, localiza la primera decisión distinta. Si dos salidas difieren, busca qué estado representa cada una.

## Intermedia · transfiere

**Resultado:** contenido inicial; rama actual no cambia..

**Razón y comprobación:** `status` muestra trabajo actual; `diff --staged` muestra selección; `show` lee archivo histórico sin cambiar rama. Si tu resultado difiere, localiza la primera decisión distinta. Si dos salidas difieren, busca qué estado representa cada una.

## Difícil · decide

**Resultado:** hashes pueden coincidir aunque archivos locales no; edición no registrada no viaja..

**Razón y comprobación:** `status` muestra trabajo actual; `diff --staged` muestra selección; `show` lee archivo histórico sin cambiar rama. Si tu resultado difiere, localiza la primera decisión distinta. Si dos salidas difieren, busca qué estado representa cada una.
