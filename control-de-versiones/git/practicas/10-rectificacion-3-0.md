# Rectifica los retos del capítulo 10

[Volver al capítulo](../capitulos/10-entrega-y-recupera-una-version.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** show etiqueta conserva tres..

**Razón y comprobación:** `git tag` da nombre a registro; `git show etiqueta:ruta` muestra archivo de ese punto; `:` separa revisión y ruta; etiqueta no es rama. Si tu resultado difiere, localiza la primera decisión distinta. Si etiqueta y rama tienen textos iguales, compara hashes antes de decir que son mismo registro.

## Intermedia · transfiere

**Resultado:** texto puede coincidir con etiqueta; historial distinto..

**Razón y comprobación:** `git tag` da nombre a registro; `git show etiqueta:ruta` muestra archivo de ese punto; `:` separa revisión y ruta; etiqueta no es rama. Si tu resultado difiere, localiza la primera decisión distinta. Si etiqueta y rama tienen textos iguales, compara hashes antes de decir que son mismo registro.

## Difícil · decide

**Resultado:** comparar referencias de etiqueta y rama; no asumir que etiqueta salió con push de rama..

**Razón y comprobación:** `git tag` da nombre a registro; `git show etiqueta:ruta` muestra archivo de ese punto; `:` separa revisión y ruta; etiqueta no es rama. Si tu resultado difiere, localiza la primera decisión distinta. Si etiqueta y rama tienen textos iguales, compara hashes antes de decir que son mismo registro.
