# Rectifica los retos del capítulo 02

[Volver al capítulo](../capitulos/02-compara-tus-cambios.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** diff normal contiene Papel; staged vacío..

**Razón y comprobación:** `git diff` contrasta trabajo con selección; `--staged` compara selección con último commit; los signos + y − identifican líneas añadidas y retiradas. Si tu resultado difiere, localiza la primera decisión distinta. Si una comparación sale vacía, mira el estado y revisa la otra antes de concluir que perdiste el cambio.

## Intermedia · transfiere

**Resultado:** staged muestra Papel; diff muestra Lápiz..

**Razón y comprobación:** `git diff` contrasta trabajo con selección; `--staged` compara selección con último commit; los signos + y − identifican líneas añadidas y retiradas. Si tu resultado difiere, localiza la primera decisión distinta. Si una comparación sale vacía, mira el estado y revisa la otra antes de concluir que perdiste el cambio.

## Difícil · decide

**Resultado:** commit contiene Papel; Lápiz queda pendiente; no usar add general..

**Razón y comprobación:** `git diff` contrasta trabajo con selección; `--staged` compara selección con último commit; los signos + y − identifican líneas añadidas y retiradas. Si tu resultado difiere, localiza la primera decisión distinta. Si una comparación sale vacía, mira el estado y revisa la otra antes de concluir que perdiste el cambio.
