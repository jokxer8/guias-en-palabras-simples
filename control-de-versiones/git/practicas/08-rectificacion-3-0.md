# Rectifica los retos del capítulo 08

[Volver al capítulo](../capitulos/08-trae-cambios-remotos-sin-integrarlos-a-ciegas.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** fetch no cambia archivo; referencia remota sí..

**Razón y comprobación:** `fetch` actualiza referencia remota; `origin/main` es referencia local de lo visto en remoto; `rev-list --left-right --count A...B` cuenta registros exclusivos de cada lado. Si tu resultado difiere, localiza la primera decisión distinta. Si ambas ramas tienen registros exclusivos, no insistas con avance directo.

## Intermedia · transfiere

**Resultado:** dos cambios verificados; ramas apuntan a mismo commit..

**Razón y comprobación:** `fetch` actualiza referencia remota; `origin/main` es referencia local de lo visto en remoto; `rev-list --left-right --count A...B` cuenta registros exclusivos de cada lado. Si tu resultado difiere, localiza la primera decisión distinta. Si ambas ramas tienen registros exclusivos, no insistas con avance directo.

## Difícil · decide

**Resultado:** divergencia; examinar ambos cambios y seguir lección 09, sin forzar..

**Razón y comprobación:** `fetch` actualiza referencia remota; `origin/main` es referencia local de lo visto en remoto; `rev-list --left-right --count A...B` cuenta registros exclusivos de cada lado. Si tu resultado difiere, localiza la primera decisión distinta. Si ambas ramas tienen registros exclusivos, no insistas con avance directo.
