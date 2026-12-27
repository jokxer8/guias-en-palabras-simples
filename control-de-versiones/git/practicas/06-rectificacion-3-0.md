# Rectifica los retos del capítulo 06

[Volver al capítulo](../capitulos/06-revierte-un-cambio-ya-registrado.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** línea desaparece; registro original permanece..

**Razón y comprobación:** `git revert` genera nuevo commit inverso; `--no-edit` conserva mensaje propuesto; `HEAD` refiere a registro actual; identificador permite elegir otro. Si tu resultado difiere, localiza la primera decisión distinta. Si la reversión no cambia lo esperado, revisa hash objetivo y estado; si aparece conflicto, deténte.

## Intermedia · transfiere

**Resultado:** segundo permanece; tercer commit inverso..

**Razón y comprobación:** `git revert` genera nuevo commit inverso; `--no-edit` conserva mensaje propuesto; `HEAD` refiere a registro actual; identificador permite elegir otro. Si tu resultado difiere, localiza la primera decisión distinta. Si la reversión no cambia lo esperado, revisa hash objetivo y estado; si aparece conflicto, deténte.

## Difícil · decide

**Resultado:** conflicto posible; revisar estado y pruebas, no borrar historial..

**Razón y comprobación:** `git revert` genera nuevo commit inverso; `--no-edit` conserva mensaje propuesto; `HEAD` refiere a registro actual; identificador permite elegir otro. Si tu resultado difiere, localiza la primera decisión distinta. Si la reversión no cambia lo esperado, revisa hash objetivo y estado; si aparece conflicto, deténte.
